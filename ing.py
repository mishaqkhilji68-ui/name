num=int(input("enter a number"))
odd=[i for i in range(1,num) if i%2!=0]
even=[i for i in range(1,num) if i%2==0]
print("odd numbers",odd)
print("even numbers",even)
fruit=["apple","banana"]
update=[fruit.capitalize()for fruit in fruit]
print("uptaded lists",update)