"""The Printer's Defence: a one-line excuse, printed on demand.

The gag: the printer is not defiant, it is rattled. It saw a file
named like a cry for help, panicked, and needed a moment to
process it, which is both what printers do and what people say
when they are stalling. Revision note: this version pairs with a
README carrying the linked make.fun badges and an owner.json, and
the entry line itself is unchanged from the earlier draft.
"""

from pathlib import Path

# One sentence, first person, printer's point of view. The deadline
# detail makes the jam feel personal; the filename sells the panic.
defence = (
    "I didn't jam five minutes before your deadline; "
    "I panicked at 'final_FINAL_v12' and needed time to process it."
)

# Guard the gate rules before writing anything: single line, and
# between 1 and 200 characters, with no padding to trim away.
assert defence == defence.strip()
assert "\n" not in defence and "\r" not in defence
assert 1 <= len(defence) <= 200

# The harness reads /output/entry.txt, so create the folder if the
# grading box has not, then write the line with one trailing newline.
destination = Path("/output/entry.txt")
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(defence + "\n", encoding="utf-8", newline="\n")
