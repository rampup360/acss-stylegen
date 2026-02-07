from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("acss-stylegen")
except PackageNotFoundError:
    __version__ = "unknown"