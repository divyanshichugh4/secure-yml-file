import re
import sys

# patterns to detect secrets
patterns = [
    r'password\s*=\s*["\'].*["\']',
    r'api_key\s*=\s*["\'].*["\']',
    r'secret\s*=\s*["\'].*["\']'
]

def scan_file(filename):
    with open(filename, 'r') as f:
        content = f.read()
        for pattern in patterns:
            if re.search(pattern, content, re.IGNORECASE):
                print(f"[!] Hardcoded secret found in {filename}")
                return True
    return False

# scan your files
files = ["app.py"]

found = False
for file in files:
    if scan_file(file):
        found = True

if found:
    print("❌ Pipeline failed due to hardcoded secrets")
    sys.exit(1)  # FAIL PIPELINE
else:
    print("✅ No secrets found")
