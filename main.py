import os

LINE = "Your session has expired. Your cart, your draft, and your will to live have all been logged out \u2014 please sign in again to mourn them."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)
print(len(LINE))
