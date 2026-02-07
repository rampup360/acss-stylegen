from openai import OpenAI
from qdrant_client import QdrantClient
from acss_stylegen.prompts import SYSTEM_PROMPT
from acss_stylegen.config import (
    QDRANT_URL,
    COLLECTION,
    EMBED_MODEL,
    CHAT_MODEL,
    TOP_K,
    MIN_SCORE,
)

client = OpenAI()
qdrant = QdrantClient(url=QDRANT_URL)


def _query_qdrant_points(embedding):
    """
    Returns a LIST of scored points regardless of qdrant-client version.
    """
    # Modern API
    if hasattr(qdrant, "query_points"):
        response = qdrant.query_points(
            collection_name=COLLECTION,
            query=embedding,
            limit=TOP_K,
            with_payload=True,
        )
        return response.points or []

    # Older API
    if hasattr(qdrant, "search"):
        return qdrant.search(
            collection_name=COLLECTION,
            query_vector=embedding,
            limit=TOP_K,
            with_payload=True,
        )

    raise RuntimeError(
        "Unsupported qdrant-client version. "
        "Please upgrade qdrant-client."
    )


def generate_stylesheet(
    question: str,
    debug: bool = False,
    strict: bool = False
) -> str:
    # 1. Embed the user question
    embedding = client.embeddings.create(
        model=EMBED_MODEL,
        input=question,
    ).data[0].embedding

    # 2. Retrieve relevant ACSS documentation points
    points = _query_qdrant_points(embedding)

    if not points:
        if strict:
            raise RuntimeError(
                "Strict mode: no ACSS documentation matched this request."
            )
        return (
            "I could not find relevant ACSS documentation to support this request.\n"
            "Please clarify what components or patterns you want styled."
        )

    # 3. Confidence score
    best_score = getattr(points[0], "score", 0) or 0

    # 4. Build documentation context
    context_blocks = []
    sources = []

    for p in points:
        payload = getattr(p, "payload", {}) or {}
        text = payload.get("text", "")
        url = payload.get("source_url", "")

        if text:
            context_blocks.append(text)
        if url:
            sources.append(url)

    context = "\n\n---\n\n".join(context_blocks)

    # 5. Guardrail: low-confidence retrieval
    low_conf_note = ""
    if best_score < MIN_SCORE:
        if strict:
            raise RuntimeError(
                f"Strict mode: insufficient ACSS documentation coverage "
                f"(best score={best_score})."
            )
        low_conf_note = (
            "\n\nNOTE: ACSS documentation coverage appears limited. "
            "Do NOT invent ACSS variables, utilities, or patterns."
        )

    # 6. Build final prompt
    prompt = f"""
ACSS Documentation Context:
    {context}
    {low_conf_note}

User Request:
    {question}
"""

    # DEBUG: show exact prompt sent to model
    if debug:
        print("\n[DEBUG] Final prompt sent to model:\n")
        print(prompt)

    # 7. Generate response
    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )

    output = response.choices[0].message.content.strip()

    # 8. Append sources
    if sources:
        sources_unique = list(dict.fromkeys(sources))
        output += "\n\nSources used:\n" + "\n".join(
            f"- {url}" for url in sources_unique
        )

    # 9. Debug output (never affects return)
    if debug:
        print("\n[DEBUG] Retrieved ACSS documentation points:")
        for p in points:
            print(
                f"- score={getattr(p, 'score', None)} "
                f"source={p.payload.get('source_url')}"
            )
        print("\n[DEBUG] Final prompt:\n")
        print(prompt)

    return output
