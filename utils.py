import hashlib
import os

def hash_object(data):
    """Hash the given data using SHA-1 and return the hexadecimal digest."""
    if isinstance(data, str):
        data = data.encode()
    return hashlib.sha1(data).hexdigest()

def ensure_git_repo():
    """Ensure the current directory is a pygit repository."""
    if not os.path.isdir(".pygit"):
        raise RuntimeError(
            "Error: Not a pygit repository . un 'python mygit.py init' first"
            )
    return True

def read_file(path):
    with open(path, "rb") as f:
        return f.read()