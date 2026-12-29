

import json
import os
try:
    with open("user.json","r") as f:
        user = json.load(f)
        print("loaded saved file")
except:
   user = {
        "zaka":"477",
        "gaza":"347",
        "book":"247",
        "look":"211",
        "juks":"233",
         "GOD":"777"        
        }
   print("no save file, starting afresh!")

def store():
    with open("user.json", "w") as f:
        json.dump(user, f)
        print("saved well")
        
def clear():
    os.system("cls" if os.name=="nt" else "clear")

def signup(username,password):
    if len(password)<4:
        print("too short")
        return
    if username in user:
        print("userrname taken")
    else:
        user[username]= password
        store()
        print("Account created successfully")
        

def  login(username,password):
    realuser = user.get(username)
    if realuser == None:
        print("user 404")
    elif password== realuser:
        print("welcome, valid user")
    else:
        print("wrong password")


def change_password(username,password,newkey):
    realuser = user.get(username)
    if realuser == None:
        print("name not exist")
    elif password != realuser:
        print("wrong passkey",username)
    else:
        user[username]= newkey
        store()
        print(" password updated")



def del_Ac(username):
    if username in user:
        confirm = input("sure to delete ? press 'YES' to delete or 'no' to cancel \n" )
        if confirm == "YES":
            del user[username]
            store()
            print("account deleted")
        else:
             print("cancelled")   
    else:
        print("user not found, boss")


def main():
    while True:
        print("\n--- menu ---","\n")
        print(" 1. signup ")
        print(" 2. login ")
        print(" 3. change_password ")
        print(" 4. delete account ")
        print(" 5. show users ")
        print(" 6. Exit \n")

        choice = input ("PICK A NO. FROM 1-6: \n")

        if choice == "1":
            u=input("username: ")
            p=input("password: ")
            signup(u,p)
        elif choice == "5":
            for eachname in user:
                print(eachname)
        elif choice == "3":
            u= input("username: ")
            old_key =input("old password: ")
            new_key = input("enter new key: ")
            change_password(u,old_key,new_key)
        elif choice == "4":
            u=input("username: ")
            del_Ac(u)
        elif choice == "2":
            u=input("username: ")
            p=input("password: ")
            login(u,p)
        elif choice == "6":
            print("goodbye")
            break    
            
        else:
            print( "options exhusted except 1 to 6")
        
            
        print(input("press enter to continue..."))
        clear()
    
if __name__=="__main__":
    main()
