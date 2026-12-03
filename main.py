import os

TEXT = "Your monthly API budget is gone. I retried one timeout 40,000 times. I've disabled myself pending your review."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
