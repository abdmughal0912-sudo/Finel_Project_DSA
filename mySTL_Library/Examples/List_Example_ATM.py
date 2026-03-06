print("Hello I am making a ATM Simulator Programe")
User_name = str(input("Enter you name: "))
Password = str(input("Enter the Password: "))

Login = []
Login.append((User_name , Password))

Name = str(input("Enter you name: "))
Pass = str(input("Enter the Password: "))
if(Name == Login[0][0] and Pass == Login[0][1]):
    print("Login SUCCESSFULLY")
else:
    print("Login Invalid")
    exit()

Cash = int(input("Enter the Amount for Balance: "))
Balance = Cash 

print("=====ATM SIMULATOR======")
print("1.Check Balance")
print("2.Deposit Money")
print("3.Withdraw Funds")

def CheckBalance(Balance):
    print(f"Account Balance: {Balance}")
    return Balance

def DepositMoney(Balance):
    Amount = int(input("Enter the Amount to Deposit"))
    Balance += Amount
    print(f"{Amount} deposited Successfully")
    print(f"New Balance {Balance}")
    return Balance

def WithdrawFunds(Balance):
    Money = int(input("Enter the Amount to Withdraw"))
    if(Money <= Balance):
        Balance -= Money
        print(f"{Money} Withdraw Successfully")
        print(f"New Balance {Balance}")
    else:
        print("Insufficient Balance!")
    return Balance

while True:
    o = int(input("Enter your Choice:"))
    match o:
        case 1:
            Balance = CheckBalance(Balance)
        case 2:
            Balance = DepositMoney(Balance)
        case 3:
            Balance = WithdrawFunds(Balance)
        case _:
            print("Invalid Character Enter")