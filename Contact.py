Contact = {}
def ShowFunction():
    print(Contact.items())
    print("name \t Contact")
    for key in Contact:
        print("{} \t {}".format(key,Contact.get(key)))

while True:
    Option = int( input("1. Add contact \n"
                   "2. Search contact \n"
                   "3. Display contact \n"
                   "4. Edit contact \n"
                   "5. Delet contact \n"
                   "6. Exit \n"
                   "Pleas chose an option between 1-6: "))
    if Option == 1:
        name = input("Add your contact name: ")
        number = input("Add your contact number: ")
        Contact[name] = number

    elif Option == 2:
        contactname = input("Search the contac: ")
        if contactname in Contact:
            print(Contact, "contac name is", Contact[contactname] )
        else:
            print("Contact not found")
    
    elif Option == 3:
        if not Contact:
            print("Contct is empty")
        else:
            ShowFunction()
    elif Option == 4:
         edit = input("Edit the contact: ")
         if edit in Contact:
             fhone = input("Change you number: ")
             Contact[edit] = fhone
             print("Contact edit successfully")
             ShowFunction()
         else:
             print("Contact is not found")
    
    elif Option == 5:
        delet = input("Delet contact: ")
        if delet in Contact:
            deleted = input("Your sure delet this contact: Yes/No")
            if deleted == "Yes" or deleted == "yes":
                Contact.pop(delet)
            ShowFunction
    else:
        print("Contact not found")

    if Contact:
        pass
    else:
        break
    