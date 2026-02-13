import subprocess
import os

def main():
    print(f"[caller] PATH: {os.environ.get('PATH')}")
    print("[caller] About to call hello_1...")
    subprocess.run("hello_1", check=False)


if __name__ == "__main__":
    main()
