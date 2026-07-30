a=int(input("Enter your age"))

# If statement no: 1
if(a%2 == 0):
    print("a is even")
# end of If statement no: 1

# If statement no: 2
if(a>18):
    print("you are above the age of consent")
    print("good for you")

elif(a<0):
    print("you are entering a invalid age")

elif(a==0):
    print("you are intering 0 which is not a valid age")

else:
    print("you are below the age of consent")
# end of If statement no: 2


print("end of program")    