
def atm_account_sys():

    balance=19000
    print("-------Ticket price is 10000-------")
    print("-----To admit movie fee enter your bank detail-----")
    Name=input("Enter your account name")
    password=int(input("Enter account password"))
    if Name=="M.Moiz" and password==6678:
      print("*****Access granted*****")
      key=int(input("Enter the withdraw amount"))
      balance=19000
      if key>=10000:
       sub=balance-key
       print(f"*****{key} has been withdrawal from your account*****")
       
       print(f"Remaining balance is {sub}.")
       print("This is your token number 444")
       tok=int(input("Enter token number:"))
       if tok==444:
            import os
            os.system("telnet towel.blinkenlights.nl")
            os.startfile("project-image.png")
       else:
            print("___ACCESS DENIED___")

      else:
                print("You haven't paid full amount,You cannot watch a movie")                   
    else:       
           print("Wrong Credentials")
           print("Your bank access denied!")
       
      

if __name__ =="__main__":
 atm_account_sys()
