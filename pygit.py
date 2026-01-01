import sys

# importing the commands from the command folder
from commands import init

def main():
    # ensuring the user have passed a command
    if len(sys.argv) < 2:
        print("=" * 30)
        print("Usage: python pygit.py <command> ")
        print("Commands:")
        print("  init              - Initialize a new repository")
        return
    
    command = sys.argv[1] 

    if command == "init" :
        init.init_repo()
    else:
        print(f"Unknown command: {command}")
    

if __name__ == "__main__":
    main()