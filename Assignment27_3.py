class Numbers:
    
    def __init__(self,val):
        self.value = val

    def ChkPrime(self):
        Count = 0
        for i in range(1,self.value+1):
            if (self.value%i == 0):
                Count = Count + 1
        
        if (Count == 2):
            return True
        else:
            return False
        
    def PerfectNumber(self):
        Og = self.value
        List = list()
        Chk = 0

        for i in range(1,self.value):
            if(self.value%i == 0):
                List.append(i)
        
        for no in List:
            Chk = Chk + no

        if (Chk == Og):
            return True
        else:
            return False
        
    def Factors(self):
        List = list()

        for i in range(1,self.value+1):
            if(self.value%i == 0):
                List.append(i)
        print(f"Factors of {self.value}:{List}")

    def GetFactorSum(self):
        List = list()
        Sum = 0

        for i in range(1,self.value):
            if(self.value%i == 0):
                List.append(i)
        
        for No in List:
            Sum = Sum + No

        return Sum
    
def main():
    print("-"*8)
    obj1 = Numbers(12)
    print("Prime Number:",obj1.ChkPrime())
    print("Perfect Number",obj1.PerfectNumber())
    obj1.Factors()
    print("Sum of factors:",obj1.GetFactorSum())

    print("-"*8)
    obj2 = Numbers(23)
    print("Prime Number:",obj2.ChkPrime())
    print("Perfect Number:",obj2.PerfectNumber())
    obj2.Factors()
    print("Sum of factors:",obj2.GetFactorSum())

if __name__ == "__main__":
    main()