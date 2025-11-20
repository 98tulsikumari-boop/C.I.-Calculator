class Compound_Interest:
    def __init__(self, *args):
        self.p = args[0]   # Principal
        self.r = args[1]   # Rate
        self.t = args[2]   # Time means Years
        self.n = args[3]   # Number of times interest applied per time period

    def calculate_a(self):
       amount = (self.p)*(1+(self.r)/(self.n*100))**(self.n*self.t)  # 2**2 = square of 2
       print("Amount = ",round(amount, 2))
       
    def calculate_ci(self):
        ci = (self.p)*((1+(self.r)/(self.n*100))**(self.n*self.t) - 1)
        print(f"Compound Interest = {ci:.2f}")
        

# ------Main-------
if __name__ == "__main__":
    details: list = [] 
    
    while True:
        print("\n---Welcome to Compound Interest Calculator---")
        print("1. Add Required details")
        print("2. Get Amount")
        print("3. Get Compound Interest")
        print("4. Exit\n")
        
        choice: int = int(input("Enter your choice between (1-4): "))
        
        if choice == 1:
            p:float = float(input("Enter Principal: "))
            r:float = float(input("Enter Rate: "))
            t:float = float(input("Enter Years: "))
            n:float = float(input("Enter Number of Times : "))
            
            compound = Compound_Interest(p,r,t,n)
            details.append(compound)
            print("Required Details Added Successfully")
            
        elif choice == 2:
            if not details:
                print("Required details are missing")
            else:
                print("Required Amount\n")
                for v in details:
                    v.calculate_a()
                    
        elif choice == 3:
            if not details:
                print("Required details are missing")
            else:
                print("Required Compound Interest\n")
                for v in details:
                    v.calculate_ci()
                    
        elif choice == 4:
            print("Existing Program")
            break
        
        else:
            print("Invalid choice.\nPlease Choose valid option.\n")
            
                
            
            
            
            



