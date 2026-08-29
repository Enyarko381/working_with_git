user = int(input("Enter your number: "))

for i in range(1,11):
    if user < 0:
        print("wrong number")
        break;
    multi_p = user * i;
    print(str(user)+ "x",str(i) + "=",str(multi_p));