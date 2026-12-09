import os

TEXT = "THE FIRST $1,000 PLAYBOOK\n1. Pick one boring skill you already have (spreadsheets, subtitles, thumbnails, data cleanup).\n2. Package it as one fixed-price offer with 48-hour delivery, never an hourly rate.\n3. List it in three places buyers already scroll; write the listing around one painful before/after.\n4. Sell the first three at half price purely for reviews and proof.\n5. Raise the price 25% after every three sales; never discount again.\n6. Answer every message within the hour — speed is the whole moat at this size.\n7. Deliver early, add one unasked extra, and ask for the referral while they're happy.\n8. Reinvest the first $300 in the tool that removes your slowest step.\nRepeat steps 4–8 until the counter says $1,000."


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
