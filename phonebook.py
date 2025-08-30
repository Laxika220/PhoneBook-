#phonebook app 
import time


phonebook = {} #dictionary of phone numbers

name = input("What is your name?: ")



while True:

    print(f"\n-----THIS IS {name}'s PHONEBOOK----")
    print("1.ADD A CONTACT")
    print("2.VIEW A CONTACT")
    print("3.DELETE A CONTACT")
    print("4.CLOSE THE PHONE BOOK")
    choice = input("Enter a number between(1-4): ")

    if choice == "1":
        cont_name = input("Contact name: ")
        cont_number = (input("Contact number: "))
        if cont_number.isdigit() and len(cont_number) == 10:
            phonebook[cont_name] = cont_number
            print(f"{cont_name} added successfully!")
        else: 
            print("Invalid number! The phone number should be of 10 digits.")

    
    elif choice == "2":
        if not phonebook:
            print(f" {name}'s Phonebook is empty.")
        else:
            print(phonebook)
        

    elif choice == "3":
        cont_name = input("Enter the contact name to delete: ")
        if cont_name in phonebook: 
            del phonebook[cont_name]
            print(f"\n{cont_name} deleted.")
        
        else:
            print("Contact not found.")
        

    elif choice == "4": 
        print(f"CLOSING {name}'s PHONEBOOK IN...")
        for i in range(3, 0, -1):
            print(i)
            time.sleep(1)
        break


