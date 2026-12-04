import os

# Planet Earth v2.0 Patch Notes — one-line changelog entry.
# Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt and prints it.
ENTRY = "Fixed: printers now print on the first attempt; regression: they still jam only when a deadline is under five minutes."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
