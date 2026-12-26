from pathlib import Path

ENTRY = "Sorry, Priya — I only said 'ship it' in my sleep. Why is it already in the release notes under my name, with Friday's launch moved up?"

print(ENTRY)
try:
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
except OSError:
    pass
