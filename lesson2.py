'''
#crush = "Thess is her name "
#goal= " pleasing GOD"
#print("nice ", crush + " who ",  goal)
'''
"""
passwrd = "Godswealth"
while True:
  if passwrd == input("enter password "):
    print("valid password, welcome boss")
    break
  else:
    print("incorrect password, try again")
    
"""
##VALIDATIONs THROUGH PASSWORD CHECK......
''' 
age = int(input(" enter your age :" ))

if age <= 9:
  print("you are a CHILD")
elif age <= 20:
            print("a TEENAGER! YOU can play now")
else: print("you can't play with TEENAGERS")
'''
'''
password =""
while password != "Godswealth":
  password = input("enter password: ")
  if password != "Godswealth":
    print("wrong password")
print("access granted: welcome boss")
'''
'''
username = input("enter user name: ")
password = input("enter password: ")

if username=="Godswealth":
  if password == "sena4612":
    print("Welcome boss")
  else: print("wrong password")
else:
  print(" wrong username: ")


count = 1
while count <= 4:
  print("count: ", count)
  count=count + 1
  print("done counting!")
'''
## directing password attempts
'''
artempt= 0
while artempt < 3:
  password = input("enter password: ")
  if password == "sena4":
    print("welcome boss")
    break
  else:
    print("wrong! enter password again:",2-artempt, "attempts")
    artempt= artempt+1
    
    if artempt == 3:
      print("account locked! too many attepmts!")
'''      
# CRITERIA FOR AGE
"""
age = int(input("enter your age: "))
if age < 12:
  print(" Good morning")
elif age < 18:
  print("Good afternoon")
else: print(" goodnight")
"""
# tial 3  and 4
'''
name= input(" enter name: ")
paskey= input("password: ") 

if name == "GOD":
  if paskey == "247":
    print("welcome valid user")
  else:
   print("INCORRECT PASKEY")
else:
  print (" wrong user name,try again !")     

count =1
while count <= 5:
  print("count:", count)
  count = count + 1
print(" done counting")


trial = 0
while trial <  3:
  userkey = input(" enter ur key: ")
  if userkey == "ten":
    print("access granted")
    break
  else: 
    print("wrong key", 2 - trial,"attempts left")
    trial = trial +1
if trial == 3:
  print("too mary tries: system block now!")  '''
  
  #use "while" when you don't know number of times
  #use "for" when number of times is known. mostly used for brute force hacking
  # rule for hacker partten .....>> 
  # list /array (contians list of password): 
  # for(it does the trying ) + if(does the checking ) + break(stops code if found)
  
'''
names = [ "great", "GOD", "is", "boss"]
for name in names:
  print("hello", name)


scores = [12,34,65,89,90, 345,878,2,32]
for score in scores:
  if score <= 50:
    print(score, "noted")
  else:
    print(score, "is above standard")
  '''
  
#bruke force tool for hacking password1
'''  
t_key = "omega"
keyz=[ "sena4", 56, 27,"doris","omega", "2pak",44]

for key in keyz:
  print("trying keys!", key)
  if key == t_key:
    print("found boss!", key)
    break
  else:
    print("wrongs keys")
    
    
my_key= "ring"
sup_key = ["set","tin","casE","Tin","tim","joe","Baaba","sink","sin","ring","dark"]
attempt = 1

for keyx in sup_key:
  print("starting",keyx, "at" ,attempt)
  
  if keyx == my_key:
    print("found key", keyx)
    break
  else:
     print("Wrong keyx/ not found")
     attempt = attempt + 1
    
sscorez = [90,45,70,20]
for scorez in sscorez:
  if scorez >= 50:
    print ("passed with ",scorez)
  else:
    print("failed with ", scorez)
'''    
#functions- use def  to start a funtion by def funtion_name(parameter or variables and values)
'''
def greet(name):
  print("hello", name)
greet( "sena" )
greet("wealthy")


def login(username, password):
  print(" trying", username ,"and", password)

login( "SUPER",360)
login(  "kelvin","c300")


def brute_force(truekey,groupkeys):
  attemptx = 1
  for key in groupkeys:
    print( "startig attempt",attemptx, key)
    if key == truekey:
      print("found proceed, user ")
      break
    else:
      print("password not found \n")
      attemptx  = attemptx + 1
      
print("-----attack_1------","\n")
brute_force("unity",["eran","11","mark","unity","son","treu","alfa"])

print("-----attack_2------","\n")
brute_force("sonic",["eran","11","mark","sonic", "treu","unity","alfa"])

# dictionaries 
# key-value pairs
# it a boxthat stores pairs thus values and names together
# it looks similar to javscript object but not  as js code
# it create new key value if the it doesnot exist

users = {
  "Godwealth": "1223",
  "Boss" : "ten",
  "God" : "247"
}
users["Bost"]="4513"

print(users,"\n")
print(users["God"], "\n")

# using the in check if the data exists
print( "Godwealth" in users)
print( "God" in users)

# using get() to checkin for data withiut crushing the system.
print(users.get("Godwealth"))

users = {
  "zmn" : "216",
  "timl" : "419",
  "philips" : "615",
  "senxo" : "719"
}

def login(username, password):
  if username in users:
    parskey = users[username]
    if password == parskey:
      print("access granted", username)
    else:
      print("wrong passwprd")
  else:
    print("username",username, "not found")
    
login("zmn","216")
'''
# other method where the system does not crush when the look up is not found using the get()
'''
def logIn(username,pincode):
  real = users.get(username)
  if real == None:
    print("USER DOES NOT EXIST")
  elif pincode == real:
    print("Entry Approved good luck")
  else:
    print("wrong password")
  
logIn("senxo","719")
'''

# CREATING THE SIGNUP FUCNTION
'''
Uuser = {
  "zmnn" : "216",
  "timml" : "419",
  "phillips" : "615",
  "senzxo" : "719"
}
def signup(staffname, passkey):
  if staffname in Uuser:
    print("name already exist")
  else:
    Uuser[staffname]= passkey
    print(" account created")
    
signup("kinn","2611")
print(Uuser)
'''
'''
# CHANGING PASSWORD FUNCTION

userr={"GOD":"247",
       "TIMO":"444", 
       "PHILIP":"667", 
       "OMEGA":"212", 
       "D.IKE":"4040"
       }
def change_pass(username, old_key,new_key):
  realuser=userr.get(username)
  if realuser == None:
    print("username 404!","\n")
  elif old_key != realuser:
    print("wrong passkey","\n")
  else:
    userr[username]=new_key
    print("password changed for", username,"\n")
    
change_pass("GOD","WRONG","NEW")
print(userr,"\n")
change_pass("TIMO","444","143")
print(userr, "\n")    
change_pass("THES","AGM","GRACE")
print(userr)
login_checker = userr.get("TIMO") 
print("NEW PASSWORD IS:", login_checker)  
    
# DELETING ACCOUNT CODE
def del_acc(username):
  if username in userr:
    del userr[username]
    print(username,"is deleted")
  else:
    print("user not found") 
 
del_acc("PHILIP")
print(userr)
  

#LESSON A == SAVING DICTIONARIES IN MEMORY THROUGH JSON-- SAVING TO A FILE ON PC

import _json
try:
  with open("dic.json", "r") as f:
    dic = _json.load(f)
    print("user already exist and ready")
except:
    
  dic = {
          "zaka":"477",
          "gaza":"347",
          "book":"247",
          "look":"211",
          "juks":"233",
          "GOD":"777"        
          }
print("starting fresh")


def storage():
  with open("dic.json","W") as f:
    _json.dump(dic,f)
    print("SAVED SUCCESSFULLY")
'''  


## trying the items() function code
'''
dic = {
          "zaka":"477",
          "gaza":"347",
          "book":"247",
          "look":"211",
          "juks":"233",
          "GOD":"777"        
          }
for ME,PU in dic.items():
  print(ME,"==",PU)'''
# for nak, val in dic.items(): items() takes two values
# print(nak, ":",val)
# print(__name__)
# for i, t enumerate(task, 1) ----  enumerate() function takes two values (variable and numbering)
# 
sena="     "
print(len(sena))
