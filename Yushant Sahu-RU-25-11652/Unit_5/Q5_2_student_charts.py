# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 5 | Question: 5.2
import os
import numpy as np, pandas as pd, matplotlib.pyplot as plt
os.chdir(os.path.dirname(os.path.abspath(__file__)))

sub = ["Maths", "Physics", "Chem", "English", "CS"]
df = pd.DataFrame(np.random.default_rng(3).integers(30, 100, (24, 5)), columns=sub)
df["Total"] = df[sub].sum(axis=1); df["Pct"] = df["Total"] / 5
df["Grade"] = pd.cut(df["Pct"], [0, 50, 60, 70, 80, 101], right=False, labels=["F", "D", "C", "B", "A"])
avg = df[sub].mean(); g = df["Grade"].value_counts().sort_index()
print(avg.round(2), "\n", g)

fig, ax = plt.subplots(); b = ax.bar(sub, avg, color="steelblue", label="Average")
ax.bar_label(b, fmt="%.1f"); ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Marks")
ax.grid(axis="y", ls="--"); ax.legend(); fig.savefig("bar.png", dpi=300)

g = g[g > 0]; fig, ax = plt.subplots()
ax.pie(g, labels=g.index, autopct="%1.1f%%", explode=[.12 if x == g.max() else 0 for x in g])
ax.set_title("Grade Distribution"); ax.legend(g.index); fig.savefig("pie.png", dpi=300)

fig, ax = plt.subplots(); ax.hist(df["Pct"], bins=8, edgecolor="k", label="Students")
ax.set(title="Percentage Distribution", xlabel="Percentage", ylabel="Students"); ax.grid(ls=":"); ax.legend()
fig.savefig("histogram.png", dpi=300); plt.show()
