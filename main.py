# Entry: Ash Father
# A small final-boss identifier that writes its name to a local file.
import os

NAME = "Ash Father"

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
# 
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(f"{NAME}\n")