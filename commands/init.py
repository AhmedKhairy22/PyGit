import os

def init_repo():
    """Initializing the new repository"""
    git_dir = ".pygit"

    # Check if a repository already exists
    if os.path.isdir(git_dir):
        print(f"epository already exists in: {os.getcwd()}")
        return
    
    # Make a foler called ==> .pygit
    # Create core subdirectories ==> objects, refs/heads
    os.makedirs(git_dir)
    os.makedirs(os.path.join(git_dir,"objects"))
    os.makedirs(os.path.join(git_dir,"refs", "heads"))

    # create the HEAD and index files
    with open(os.path.join(git_dir, "HEAD"), "w") as f:
        f.write("ref: refs/heads/main\n")

    with open(os.path.join(git_dir, "index"), "w") as f:
        f.write("")

    # Print success message
    print(f"Initialized empty repository in {os.getcwd()}/.pygit/")
    