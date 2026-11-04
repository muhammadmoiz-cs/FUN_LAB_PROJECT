import keyboard
import pyfiglet
import pyttsx3


engine=pyttsx3.init()
engine.say("Welcome to FunLab ")
text="Welcome to Fun_Lab"
print(pyfiglet.figlet_format(text))
engine.say("Press tab to continue")
engine.runAndWait()
print("Press tab to continue")
keyboard.wait("tab")
print("Continuing....")

def fun1():
 import pyttsx3
 engine=pyttsx3.init()
 text2="-----IN FUN_LAB YOU CAN WATCH A STAR WARS MOVIE-----  "
 text3="IT WOULD BE YOUR CHOICE YOU WANT IT FOR FREE OR PAY DIRECTLY"
 engine.say(text2)
 engine.say(text3)
 engine.runAndWait()
 print(text2)
 print("\n",text3)


def fun2():
 key=input("\nDo you want it for free or wanna pay for it?").strip().lower()
 if key =="free":
    print("TO GET A FREE SUBSCRIPTION YOU HAVE TO FINISH THE GAME")
    print("------------------------------------------------------")
    print("TO WIN THE GAME YOU HAVE TO GUESS A RANDOM NUMBER BETWEEN(1 TO 100)")
    print("------------------------------------------------------")
    print("YOU HAVE TO GUESS IN 5    TRYS OTHERWISE YOU WILL LOSE THE GAME")
    print("Are you ready! let go")
  
    import random,sys
    rand=random.randint(0,100)
    import pyttsx3
    guess_correctly=True
    n=0
    TRY=["First","Second","Third","Fourth","Fith"]
    try:
     while n<5:
      guess=int(input(f"Enter your {TRY[n]} guess"))
      n+=1
      if guess==rand:
       engine=pyttsx3.init()
       print("Congratulation you guess the number and won the game!")
       engine.say("Congratulation you guess the number and won the game")
       print("ENJOY YOUR MOVIE")
       engine.say("Enjoy your movie")
       engine.runAndWait()
       import os
       os.system("telnet towel.blinkenlights.nl")
       import os
       os.startfile("project-image.png")
       guess_correctly=False
       break
      else:
       print("Wrong Answer!")
      if guess>rand:
       print("Guess is high!")
      if guess<rand:
       print("Guess is low!")
    except:
     print("Invalid entry")
     print("For better experience restart the program")
     sys.exit()
    if guess_correctly:
     print("Oops! You lose the game")
     print(f"Number was {rand}")
     print("Now you have to pay for it")
     import Project_Atm
     import os
     Project_Atm.atm_account_sys()
     os.startfile("project-image.png")
     

 if key =="pay":
  import Project_Atm
  Project_Atm.atm_account_sys()
  

final_text="Thankyou for visiting our Funlab"
engine.say(final_text)
engine.runAndWait()
print(pyfiglet.figlet_format(final_text))
     
fun1()
fun2()
    
 




