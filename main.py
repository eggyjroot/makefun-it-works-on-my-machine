"""It Works on My Machine: One Line Excuse entry.

The excuse is built on a single-boundary overflow: every test fixture
stopped at 30,000 tickets, so the signed 16-bit counter was never
exercised past 32,767. Ticket 32,768 wraps the counter to -32,768;
the gates read the crowd as minus one fan and the final kicks off to
empty seats. One number carries the whole confession: the fixture
ceiling (30,000), the wrap point (32,768) and the permanent
consequence (a final nobody saw) are all visible in one read.
"""

ENTRY = 'It works on my machine because tests stopped at 30,000; at 19:05 Priya sold ticket 32,768, my 16-bit counter flipped negative, gates read fans as minus one, and the final kicked off to empty seats.'

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
