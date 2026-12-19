# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 1 | Question: 1.1
def num(p):
    while True:
        try:
            n = int(input(p))
            if n > 0: return n
        except ValueError: pass
        print("Enter a positive whole number.")

while True:
    print("\n1.Prime factors  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Future  0.Exit")
    c = input("Choice: ")
    if c not in list("012345"):
        print("Invalid choice"); continue
    if c == "0": break
    if c == "5": pass                      # placeholder for future option
    elif c == "1":
        n = num("Number: "); m, d, f = n, 2, []
        while d * d <= m:
            while m % d == 0: f.append(d); m //= d
            d += 1
        if m > 1: f.append(m)
        print("Prime factors:", f, "-> PRIME" if n > 1 and f == [n] else "-> NOT prime")
    elif c == "2":
        s = str(num("Number: "))
        print("Armstrong:", sum(int(i) ** len(s) for i in s) == int(s), "| Palindrome:", s == s[::-1])
    elif c == "3":
        a, b = num("First: "), num("Second: "); x, y = a, b
        while y: x, y = y, x % y
        print("GCD =", x, "| LCM =", a * b // x)
    else:
        r = num("Rows: ")
        for i in range(1, r + 1):
            print(" " * (r - i), end="")
            for j in range(1, i + 1): print(j, end=" ")
            print()
