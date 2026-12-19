# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 1 | Question: 1.3
n = int(input("Students: "))
S = tuple((int(input("Roll: ")), input("Name: "), tuple(int(input(f"Marks {i + 1}: ")) for i in range(4)))
          for _ in range(n))
grade = lambda p: "A" if p >= 80 else "B" if p >= 65 else "C" if p >= 50 else "D" if p >= 40 else "F"
R = tuple((r, nm, sum(m), sum(m) / 4, grade(sum(m) / 4), all(x >= 40 for x in m)) for r, nm, m in S)
print(f"\n{'Roll':<6}{'Name':<12}{'Total':>6}{'%':>8}{'Grade':>6}")
for r, nm, t, p, g, _ in R: print(f"{r:<6}{nm:<12}{t:>6}{p:>8.2f}{g:>6}")
print("Topper:", max(R, key=lambda x: x[3])[1], "| Lowest:", min(R, key=lambda x: x[3])[1])
print("Subject averages:", [round(sum(s[2][i] for s in S) / n, 2) for i in range(4)])
print("Passed all subjects:", sum(r[5] for r in R))
print("Rank list:", tuple(r[1] for r in sorted(R, key=lambda x: -x[3])))
