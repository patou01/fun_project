import subprocess
import os

env = os.environ
env["VIRTUAL_ENV"] = "/home/drooppi/PycharmProjects/fun_project/.venv"
env["PATH"] = f"/home/drooppi/PycharmProjects/fun_project/.venv/bin:" + env.get("PATH", "")
env["VIRTUAL_ENV_PROMPT"] = ".venv"
subprocess.run(["call_me_maybe"], env=env)
