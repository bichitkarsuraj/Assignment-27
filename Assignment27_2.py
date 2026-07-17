class BankAccount:
    ROI = 10.5

    def __init__(self,cust_name,cust_amount):
        self.Name = cust_name
        self.Amount = cust_amount
    
    def Display(self):
        print("Name:",self.Name)
        print("Balance:",self.Amount)

    def Deposit(self):
        print("Enter amount to deposit:")
        dep_amt = int(input())
        self.Amount = self.Amount + dep_amt
    
    def Withdraw(self):
        print("Enter amount to withdraw:")
        wid_amt = int(input())
        if (wid_amt > self.Amount):
            print("Insufficent balance :(")
        else:
            self.Amount = self.Amount - wid_amt

    def CalculateInterest(self):
        Intrest = (self.Amount * BankAccount.ROI) / 100
        print(f"Intrest:{Intrest}")

def main():
    
    obj1 = BankAccount("Suraj",10000)
    obj1.Display()
    obj1.Deposit()
    obj1.Withdraw()
    obj1.CalculateInterest()
    print("-"*8)

    obj1 = BankAccount("Priti",15000)
    obj1.Display()
    obj1.Deposit()
    obj1.Withdraw()
    obj1.CalculateInterest()

if __name__ == "__main__":
    main()