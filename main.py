ENTRY = 'It works on my machine because tests stopped at 30,000; at 19:05 Priya sold ticket 32,768, my 16-bit counter flipped negative, gates read fans as minus one, and the final kicked off to empty seats.'

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
