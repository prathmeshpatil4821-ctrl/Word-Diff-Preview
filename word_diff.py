import difflib
import sys

def main():
    if len(sys.argv) != 3:
        print("Usage: python word_diff.py OLD NEW")
        return 1
    old = sys.argv[1].split()
    new = sys.argv[2].split()
    if len(old) > 200 or len(new) > 200:
        print("Use no more than 200 words per text")
        return 1
    changes = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for tag, i, j, k, l in changes.get_opcodes():
        if tag in ("delete", "replace"):
            print("- " + " ".join(old[i:j]))
        if tag in ("insert", "replace"):
            print("+ " + " ".join(new[k:l]))
    if old == new:
        print("No changes")
    return 0

if __name__ == "__main__":
    sys.exit(main())
