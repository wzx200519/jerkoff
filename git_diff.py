import subprocess
print(subprocess.check_output(["git", "diff", "master"], text=True))
