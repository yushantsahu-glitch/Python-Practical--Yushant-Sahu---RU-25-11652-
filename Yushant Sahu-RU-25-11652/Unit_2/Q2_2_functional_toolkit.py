# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 2 | Question: 2.2
count = 0
def op():
    global count                      # global scope
    count += 1
def fact(n): op(); return 1 if n <= 1 else n * fact(n - 1)
def fib(n): op(); return n if n < 2 else fib(n - 1) + fib(n - 2)
def rsum(l): op(); return 0 if not l else l[0] + rsum(l[1:])
def bsearch(l, t, lo, hi):
    op()
    if lo > hi: return -1
    m = (lo + hi) // 2
    return m if l[m] == t else bsearch(l, t, m + 1, hi) if l[m] < t else bsearch(l, t, lo, m - 1)
def greet(name, msg="Hello", end="!"): op(); return f"{msg}, {name}{end}"

while True:
    c = input("\n1.Recursion 2.Args & scope 3.Pipeline 0.Exit: ")
    if c == "1":
        n = int(input("n: ")); l = sorted(int(x) for x in input("List of ints: ").split())
        print("Fact:", fact(n), "| Fib:", [fib(i) for i in range(n + 1)], "| Sum:", rsum(l))
        print("Index of target:", bsearch(l, int(input("Search: ")), 0, len(l) - 1))
    elif c == "2":
        print(greet("Asha"), greet("Ravi", "Namaste"), greet(end="...", name="Om"))
        x = "local"; print("Local x:", x, "| Global ops count:", count)
    elif c == "3":
        d = [float(x) for x in input("Numbers: ").split()]
        pos = list(filter(lambda x: x >= 0, d))
        print("No negatives:", pos, "\nEvens:", list(filter(lambda x: x % 2 == 0, pos)))
        print("10% off:", list(map(lambda x: round(x * .9, 2), pos)), "\nSquares:", list(map(lambda x: x ** 2, pos)))
    elif c == "0": print("Total operations:", count); break
