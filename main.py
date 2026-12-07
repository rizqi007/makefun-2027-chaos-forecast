"""The 2027 Chaos Forecast Open entry.

Writes a single-line forecast of how chaotic the 2027 economic
crisis will be to /output/entry.txt.
"""

import os

ENTRY = "In March 2027, a Jakarta vendor watches eggs hit Rp8,000 each and shouts, 'Bro, my omelette costs more than my motorbike!'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
