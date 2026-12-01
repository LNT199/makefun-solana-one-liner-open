import os

LINE = "Solana moves your money in under a second for less than a penny, and the internet finally learned to send cash."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
