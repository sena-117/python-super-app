import json
import os


try:
    with open("bank.json") as f:
        account = json.load(f)

except FileNotFoundError:
    account = {}
    
# automatic clearer function of the system through commandline interface
def clear():
    os.system("cls" if os.name=="nt" else "clear")


def saver_ac():
    with open ("bank.json","w")as f:
        json.dump(account,f)
    print("saved well")


def create_acc(username):
    if username in account:
        print("already exist")
        return
    try:
        amount = int(input("start deposit: \n"))
    except ValueError:
        print("please type a number ,not letters")
        return
    if amount < 0:
        print("negative amount not allowed")
        return
    
    account[username]= amount
    saver_ac()
    print("create successfully")

def deposite(username):
    if username not in account:
        print(username, " NoT Exist !!!! \n")
        return
    try:
        amount = int(input('how much do you want to deposite: '))
    except ValueError:
        print('enter amount in numbers')
        return

    if amount <= 0:
        print('deposite amount must be more than 0.00')
        return
    
    account[username]= account[username] + amount
    saver_ac()
    print("You deposited:", amount,"New-balance",account[username])
        
def withdraw(username):
    if username not in account:
        print("not found \n")
        return
    
    try:
        amount = int(input("enter amount to withdraw: \n"))
    except ValueError:
        print("please enter amount in figure")
        return
    
    if amount <=0:
        print("must be more than 0"
              )
    if amount > account[username]:
        print("\n not enough fund for withdrawal ")
        return
    
    account[username]= account[username]-amount
    saver_ac()
    print("cash withdrew for", amount,"current balance:",account[username])


def check_bal(username):
    if username not in account:
        print("not found ")
        return
    
    print("\n Hi!! ", username ," \n your current balance amount to GHC",account[username],".00")

def show_all_ac():
    if len(account)== 0:
        print ("no record found")
        return
    print("------ ACCOUNT------")

    for name, bal in account.items():
        print(name,":",bal, "\n")
        
def delete_acc(username):
    if username not in account:
        print("not found ")
        return
    del account[username]
    saver_ac()

def main():
    
    ## WANT TO CREATE HISTORY OF TRANSACTION
    balance= 0
    history =[]
    
    
    while True:
        print("\n ---Bank-Menu---\n")
        print("1. Create Account ")
        print("2. deposit ")
        print("3. withdraw ")
        print("4. check balance ")
        print("5. show all Accounts ")
        print("6. delete account ")
        print("7. Exit ")
        choice = input("\n Pick Your Option \n")
       


        if choice =="1":
            u = input("username: \n")
            create_acc(u)

        elif choice == "2":
            u = input("enter username: \n")
            deposite(u)
            
        elif choice == "3":
            u = input("enter username: \n")
            withdraw(u)
                
        elif choice == "4":
            u = input("enter username: \n")
            check_bal(u)

        elif choice == "5":
            show_all_ac()

        elif choice == "6":
            u =input("enter user name:  ")
            delete_acc(u)
            
        elif choice == "7":
            print("bye")
            break
        else:
            print("invalid request! choose a number from 1 to 6 ")

        input("\n press enter to continue.....")
        clear()

if __name__=="__main__":
    main()






    
