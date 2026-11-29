"""Print runtime system and environment information."""
import platform
import sys

def main():
    print(f"OS: {platform.system()} {platform.release()} ({platform.version()})")
    print(f"Architecture: {platform.machine()}")
    print(f"Python: {sys.version.split()[0]} ({platform.python_implementation()})")

if __name__ == "__main__":
    main()
