number=int(input("Enter the number: "))
num=str(number)
count=0
for i in range(len(num)):
    digit=number%10
    number=number//10
    count=count+1
print(count)
