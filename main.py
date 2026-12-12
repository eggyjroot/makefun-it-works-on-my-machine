"""It Works on My Machine: One Line Excuse entry (R2 remedial FONT4).

The excuse names a property that exists only on my machine: the logo
font Meridian Serif lives only on my laptop, so the CEO's 9:02 unveil
fell back to Comic Sans in front of 40,000 customers. One glance
carries the whole confession: the missing font, the exact hour, the
status audience, and a bank that giggles.
"""

import os

TEXT = "It works on my machine because our logo font, Meridian Serif, lives only on my laptop; at 9:02 the CEO unveiled the bank's new logo in Comic Sans, and 40,000 customers watched our bank giggle."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
