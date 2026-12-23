import os

ENTRY = (
    "[subject], fills frame, eye level, 50mm, warm low sun from left, "
    "muted tones, long shadow toward camera\n"
    "long shadow raking toward camera"
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
