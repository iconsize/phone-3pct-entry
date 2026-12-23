# Your Phone at 3%: A One-Line Comedy Contest
# Writes the entry text (100 characters) to /output/entry.txt.
# OUTPUT_DIR overrides the output directory for local testing only.
import os

TEXT = 'At 3%, I have seen things: 47 open tabs, no charger, and a man filming vertically in a thunderstorm.'

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
