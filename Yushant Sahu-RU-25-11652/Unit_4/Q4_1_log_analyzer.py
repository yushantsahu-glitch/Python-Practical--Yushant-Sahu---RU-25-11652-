# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 4 | Question: 4.1
import os, random
from collections import Counter
from datetime import datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))

with open("server.log", "w") as f:                         # write mode
    for i in range(24):
        f.write(f"2026-12-19 10:{i:02d}:00 {random.choice(['INFO', 'WARNING', 'ERROR'])} Task {random.randint(1, 5)} completed\n")

with open("server.log") as f: lines = f.readlines()        # read mode
words = " ".join(lines).split()
lv = Counter(l.split()[2] for l in lines)
top5 = Counter(w.lower() for l in lines for w in l.split()[3:]).most_common(5)

with open("report.txt", "w") as f:
    f.write(f"Lines: {len(lines)}\nWords: {len(words)}\nChars: {sum(map(len, lines))}\n")
    f.write(f"Severity: {dict(lv)}\nTop 5 words: {top5}\n")
with open("audit.txt", "a") as f: f.write(f"Report generated at {datetime.now()}\n")   # append mode
print(open("report.txt").read())
