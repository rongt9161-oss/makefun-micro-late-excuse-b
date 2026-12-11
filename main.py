import os

# Entry for make.fun: Funniest One-Line Excuse for Being Late.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "I was on time in my head: I rehearsed leaving, visualized the train, and arrived mentally — my body just missed the connection."
# 127 characters — inside the 1-200 gate. No trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
