# Joke mechanism: the printer reframes its jam as an emotional reaction
# to the file name, then lands on "process it" as a printer pun.
import os

ENTRY = (
    "I didn't jam five minutes before your deadline; "
    "I panicked at 'final_FINAL_v12' and needed time to process it."
)

assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 200
assert ENTRY.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY + "\n")
