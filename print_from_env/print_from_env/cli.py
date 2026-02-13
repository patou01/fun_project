import sys
import os


def main():
    print(f"sys.executable: {sys.executable}")
    print(f"sys.prefix: {sys.prefix}")
    print(f"sys.base_prefix: {getattr(sys, 'base_prefix', 'N/A')}")
    print(f"sys.path: {sys.path}")
    print(f"VIRTUAL_ENV: {os.environ.get('VIRTUAL_ENV', 'Not set')}")
    print(f"PATH: {os.environ.get('PATH', 'Not set')}")
    print(f"PYTHONPATH: {os.environ.get('PYTHONPATH', 'Not set')}")
    print("All environment variables containing 'VIRTUAL' or 'PYTHON':")
    for k, v in os.environ.items():
        if 'VIRTUAL' in k or 'PYTHON' in k:
            print(f"{k}={v}")

if __name__ == "__main__":
    main()
