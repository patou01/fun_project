# What this is

Just a random, weird, useless project that I made to understand how `venv` works.
Mainly because it broke in a work setting and I wanted to figure out the solution while keeping it
to myself.

The project essentially does nothing.

## print_from_env

A simple package, its only job is to print some system/env vars. Provides the cli `hello_1`.

## call_the_print

Provides `call_me_maybe` which calls `hello_1` over `subprocess.

## try_me.py

The entry point. It calls `call_me_maybe` inside a `venv` at `.venv`.

# Usage

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ./print_from_env
pip install -e ./call_the_print
python3 try_me.py
deactivate
python3 try_me.py
```

The output of both try_me.py should be the same, despite having never installed the packages in the global env.
