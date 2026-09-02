acc=int(input("enter the acc"))
card=input("insert the card")
pwd=int(input("enter the pin"))
if card=='c':
    print("welcome Nanditha")
    if pwd==1234:
        while True:
            option=int(input('''choose the option: 1.balance enquiry 2.withdraw'''))
            if option == 1:
                print("Your balance is:",acc)
            elif option == 2:
                amount=int(input("enter the amount:"))
                if amount <= acc:
                    balance = acc-amount
                    print("current balance:",balance)
                else:
                    print("Insufficient Balance")
    else:
        print("incorrect password")
else:
    print("invalid card")
                    
            
