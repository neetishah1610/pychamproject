username=input("enter username: ")
password=int(input("enter password: "))
if(username=="dinesh"):
    if(password==1234):
        print("Login Successfully")
    else:
        print("password incorrect")
else:
    print("invalid credentials")
