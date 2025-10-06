username = "admin"
password = "1234"

attempts = 0

while attempts < 3:
    user = input("Enter your username: ")
    pass1 = input("Enter your password: ")

    if user == username and pass1 == password:
        
        N = int(input("Enter a number N: "))
        for i in range(2, N+1):       
            for div in range(2, i):  
                if i % div == 0:      
                    break
            else:
                print(i)
        
    else:
        attempts += 1
        if attempts < 3:
            print("Try again")

if attempts == 3:
    print("Your account has been blocked")
