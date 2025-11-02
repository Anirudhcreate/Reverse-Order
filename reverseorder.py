n=int(input("Enter the number: "))
c=0
while n > 0:
    n//= 10
    c+=1
print("There are " , c, "digits in the number you entered")
