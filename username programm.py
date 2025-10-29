def createUsername(existingUsers):
 
        fName = input("Enter First Name: ")
        sName = input("Enter Surname: ")
        num = 1
        username = sName + fName[0] + str(num)
        while username in existingUsers:
            num = num + 1
            print("Username already exist"  +  username)
            username = sName + fName[0] + str(num)
        print("Username is unique" + username)
        print(f"New username is {username}")
        return True
            
            
            
        
        
   
        
            


        
    



existingUsers = ["BanksR1" ,"BanksR2" ,"HuntJ1"]
print(createUsername(existingUsers))
