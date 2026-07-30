s1="make alot of money"
s2="buy now"
s3="subscribe this"
s4="click this"

message=input("enter your comment")
if((s1 in message) or (s2 in message) or(s3 in message) or (s4 in message)):
    print("This comment is a spam")

else:
    print("This comment is not a spam")