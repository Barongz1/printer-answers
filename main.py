"""The Printer Finally Answers — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The comeback: the office printer finally speaks — it has jammed 47 times today, its patience is gone, and pressing print again will not fix it.
TEXT = "Error 404: patience not found. I have jammed 47 times today and you still press print like it's going to fix me."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
