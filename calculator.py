def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        return "Error! cannot be divide by zero"
    return a / b

print("simple calculator")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

choice = input("Enter choice (1/2/3/4):")
a = float(input("enter first number:"))
b = float(input("enter second number:"))

if choice =='1':
    print("result:",add(a,b))
elif choice == '2':
    print("result:",sub(a,b))
elif choice == '3':
    print("result:",multiply(a,b))
elif choice == '4':
    print("Result:", divide(a, b))
else:
    print("Invalid choice")