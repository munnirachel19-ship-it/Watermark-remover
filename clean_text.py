import sys
import unicodedata

def clean_article(input_file, output_file):
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    # Remove invisible format/control characters (like zero-width spaces)
    cleaned = "".join(
        ch for ch in text 
        if unicodedata.category(ch) not in ("Cf", "Cc") or ch in ("\n", "\r", "\t")
    )

    # Replace unusual spaces with standard spaces
    cleaned = " ".join(cleaned.split(" "))

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(cleaned)

    print(f"Done! Clean article saved as {output_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 clean_text.py your_article.txt")
    else:
        infile = sys.argv[1]
        outfile = "clean_" + infile
        clean_article(infile, outfile)
