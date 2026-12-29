import json
import os

try:
    with open("todo.json") as f:
        tasks = json.load(f)
        print("loaded file ready")
except FileNotFoundError:
    tasks = []
    print("starting ar-fresh")

def clear():
    os.system("cls" if os.name == "nt" else "clear")
    
def save_task():
    with open ("todo.json", "w") as f:
        json.dump(tasks, f)
        print("saved successfully")


def add_task():
  task =input("what do you want to do? \n")
  if task == "":
    print(" Cannot add empty task")
    return
  
  tasks.append(task)
  save_task()

def show_tasks():
  if len(tasks) == "":
    print("no tasks available")
    return
  
  print("------ YOUR TASKS ------")
  for i, t in enumerate(tasks,1):
    print(i,".",t)
    
def delete_task():
  show_tasks()
  if len(tasks)== 0:
    return

  try:
    num=int(input("ENTER TASK NUMBER:  "))
  except ValueError:
    print("please type a number not letter!")
    return
  
  if num <1 or num > len(tasks):
    print("that number does not exist")
    return
  
  removed =tasks.pop(num-1)
  save_task()
  print("Delete: ", removed)
  
def done():
  show_tasks()
  if len(tasks)== 0:
    return
  
  try:
    num = int(input("which number are you done with? "))
  except ValueError:
    print("please enter a number !! not letters")
    return
  
  if num <1 or num >len(tasks):
    print("that number doesn't exist")
    return
  
  tasks[num -1] = " ✅ "+tasks[num - 1]
  save_task()
  print("marked as done!! ")
    
def edit_task():
  show_tasks()
  if len(tasks)==0:
    return
  
  try:
    num=int(input("enter the number for the task you want to edit: ")) 
  except ValueError:
    print("enter a number ")
    return

  if num <1 or num > len(tasks): 
   print("NO RECORD OF TASKS")
   return
   
  edit=input("add task: \n")
  if len(edit)== 0:
    print("empty strings avoided:")
    return
  
  tasks[num - 1]=edit 
  save_task()
  

      
def main():
  while True:
    print("-------- TODO MENU --------")
    print(" 1. ADD TASK")
    print(" 2. SHOW SAVED TASKS")
    print(" 3. DELETE-TASK")
    print(" 4. MARK TASK")
    print(" 5. EDIT TASK")
    print(" 6. EXIT")    
    choice= input("\n pick an option: ")
    
    if choice == "1":
      add_task()
    elif choice== "2":
      show_tasks()
    elif choice == "3":
      delete_task()
    elif choice == "4":
      done()
    elif choice == "5":
      edit_task()
    elif choice == "6":
      print("Goodbye!!!")
      break
    else:
      print("invalid option ! pick 1 to 3")
      
    input("\n Press Enter to continue...") 
    clear()
    
if __name__=="__main__":
  main()