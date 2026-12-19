# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 3 | Question: 3.1
class Bank:
    count, rate = 0, 4.0                       # class variables
    def __init__(self, no, name, bal=0):
        self._no, self.name, self.__bal, self.hist = no, name, bal, []
        Bank.count += 1
    @property
    def bal(self): return self.__bal
    def deposit(self, a):
        if a <= 0: raise ValueError("Invalid amount")
        self.__bal += a; self.hist.append(f"Deposit {a}")
    def withdraw(self, a):
        if a <= 0 or a > self.__bal: raise ValueError("Invalid amount / insufficient funds")
        self.__bal -= a; self.hist.append(f"Withdraw {a}")
    def transfer(self, other, a):
        self.withdraw(a); other.deposit(a); self.hist.append(f"Sent to {other._no}")
    @classmethod
    def set_rate(cls, r): cls.rate = r
    @staticmethod
    def valid(no): return no.isdigit() and len(no) == 6

acc = {}
while True:
    c = input("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement 6.Set rate 0.Exit: ")
    try:
        if c == "1":
            no = input("6-digit A/C no: ")
            if not Bank.valid(no) or no in acc: print("Invalid/duplicate number")
            else: acc[no] = Bank(no, input("Name: "), float(input("Opening balance: ")))
        elif c in "234":
            a = acc[input("A/C no: ")]
            if c == "4": a.transfer(acc[input("To A/C: ")], float(input("Amount: ")))
            else: (a.deposit if c == "2" else a.withdraw)(float(input("Amount: ")))
            print("Balance:", a.bal)
        elif c == "5": a = acc[input("A/C no: ")]; print(*a.hist, "Balance:", a.bal, sep="\n")
        elif c == "6": Bank.set_rate(float(input("New rate: "))); print("Rate:", Bank.rate, "| Accounts:", Bank.count)
        elif c == "0": break
    except (ValueError, KeyError) as e: print("Error:", e)
