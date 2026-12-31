# Word Diff Preview

Compare two original, short texts (up to 200 words each) without reading any files. Whitespace-only differences are ignored; comparisons are case-sensitive.

**How it works:** Split each string into words, find matching sequences with difflib, and show removals (-) and insertions (+).

```sh
python word_diff.py "robot moves left" "robot moves right"
```
Expected:
```text
- left
+ right
```
No extra packages.
