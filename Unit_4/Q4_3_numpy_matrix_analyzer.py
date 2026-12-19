# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 4 | Question: 4.3
import numpy as np
rng = np.random.default_rng(1)
a = rng.uniform(1000, 5000, 120).round(2)                 # 1D, 120 values
a[[5, 40, 77]] = -1                                       # invalid values
m = a.reshape(30, 4); w = m.reshape(3, 10, 4)             # (30,4) and (3,10,4)
med = np.ma.median(np.ma.masked_less(m, 0), axis=0).data  # masked medians per column
m = np.where(m < 0, med, m)                               # replace invalid (broadcasting)
print("Column sum :", m.sum(0).round(1), "\nColumn mean:", m.mean(0).round(1), "\nColumn std :", m.std(0).round(1))
print("Row sum (first 3 days):", m.sum(1)[:3].round(1), "| Best day per store:", m.argmax(0) + 1)
print("Week 2, store 3:", m.reshape(3, 10, 4)[1, :, 2], "\nFirst 3 days, 2 stores:\n", m[:3, :2])
p = np.percentile(m, 90); print(f"90th percentile {p:.1f} -> outliers:", np.sort(m[m > p]))
print("Day-1 % share:", (m[0] / m[0].sum() * 100).round(2))
print("After tax Day 1:", (m[0] * (1 + np.array([.18, .12, .18, .05]))).round(2))
