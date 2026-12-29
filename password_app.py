import random
import string
import os


def clear():
  os.system("cls" if os.name=="nt" else "clear")




def main():
  while True:
    print("------- Password Generator -------")
    print("    1.  Generate password         ")
    print("    2.  Exit to  Super App        ")
    choice=input("pick anyone of the options: ")

    if choice =="1":
      
      try:
        length = int(input("how long? e.g. 12: \n"))
      except ValueError:
        print("plese type a number")
        continue
      
      if length < 4:
        print("too short try again!")
        continue
      letters= string.ascii_letters
      numbers= string.digits
      symbols= "!@#$%^&*_/"
      all_char= letters + numbers + symbols
      
      password = ""
      for i in range(length):
        password += random.choice(all_char)
       
      print("your new password is: ", password)
        
    elif choice== "2":
      print("\n Getting back to the Super App!!  Bye!!👋 \n")
      break
      
    
    else:
      print("invalid option 1 or 2")
      
    input("\n Press Enter to continue..!!")
    clear()
    
if __name__=="__main__":
  main()  
      
      
    
    