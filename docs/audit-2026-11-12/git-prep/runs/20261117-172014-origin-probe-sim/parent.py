# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import subprocess, sys
r = subprocess.run([sys.executable, "-c", "import athena; print(athena.__file__)"], capture_output=True, text=True)
print(r.stdout.strip())
