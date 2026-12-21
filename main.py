import os
ENTRY = "Sorry I'm late — your chimney has two-factor authentication, and the reindeer kept failing the 'select all traffic lights' test."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(os.path.join(out, "entry.txt"), 0o644)
except OSError:
    pass
print(ENTRY)
