import platform
import sys

def main():
    print("This is my Docker Build")
    print("Of course with a small change")
    print(f"Python version: {sys.version}")
    print(f"Platform: {platform.platform()}")
    print("_____Done_____")

if __name__ == "__main__":
    main()
