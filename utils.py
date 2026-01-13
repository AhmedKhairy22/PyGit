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
    
def write_object(obj_hash, data):
    """to write the objects in thier proper dirctories"""
    obj_dir = os.path.join(".pygit", "objects", obj_hash[:2])
    obj_file = os.path.join(obj_dir, obj_hash[2:])

    os.makedirs(obj_dir, exist_ok=True)

    with open(obj_file, "wb") as f:
        f.write(data)

def read_object(hash_obj):
    """read the objects from thier dirctories"""
    obj_path = os.path.join(".pygit", "objects", hash_obj[:2], hash_obj[2:])

    with open(obj_path, "rb") as f :
        return f.read()