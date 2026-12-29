import os

def clear():
    os.system("cls" if os.name=="nt" else "clear")


def main():
  while True:
    print("-------calculator-------")
    print(" 1. ADD ")
    print(" 2. SUBTRACT ")
    print(" 3. DIVIDE ")
    print(" 4. MULTIPLY ")
    print(" 5. EXIT \n")
    
    choice = input("enter your option \n")
    if choice not in["1","2","3","4","5"]:
      print("try again bye")
      continue
   
    if choice == "5":
        print("goodbye")
        break
        
    try:
      num1 = float(input("Enter your 1st number:  "))
      num2 = float(input("Enter your 2nd number:  "))
    except ValueError:
      print("please type numbers")
      continue
      
    
    
    if choice == "4":
      print("Result : ", num1 * num2)
    elif choice == "2":
      print("Result : ", num1 - num2)
    elif choice == "1":
      print("Result ", num1 + num2)  
    elif choice == "3":
      if num2 ==0:
        print("cannot divide by 0")
      else:
        print("Result : ", num1 / num2 )
    
    input("presss enter to clear")
    clear()


if __name__=="__main__":
  main()