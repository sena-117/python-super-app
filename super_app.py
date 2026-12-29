import  bank_app
import todo_app
import password_app
import apply_OH
import calculator_app
import os


def clear():
  os.system("cls" if os.name=="nt" else "clear")


def main(): 
  while True:
    print("\n ------- SUPER APP -------- \n")
    print("=============================")
    print("1. Bank App 💰")
    print("2. Todo App 📝")
    print("3. Password Geerator 🔑")
    print("4. Calculator 🧮 ")
    print("5. Apply Ac")
    print("6. exxit ")
    print("=============================")
    choice =input("pick an option:  \n")
      
    if choice =="1":
      bank_app.main() 
    elif choice == "2":
      todo_app.main()        
    elif choice == "3":
      password_app.main()            
    elif choice == "4":
      calculator_app.main()      
    elif choice == "5":
      apply_OH.main()
    elif choice == "6":
      print("bye")
      break      
    else:
      print("invalid request! choose a number from 1 to 6 ")

  

if __name__=="__main__":
  main()
