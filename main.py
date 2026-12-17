import os

# Umbrella's own voice: untracked, unbothered, gone.
TEXT = "You AirTagged your keys, wallet, even the dog, but not me — so I took the hint and let you find yourself in the rain for once."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
