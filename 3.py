def add(p, q):

    return p + q
def subtract(p, q):

    return p - q
def multiply(p, q):

    return p * q
def divide(p, q):

    return p / q

print("please select the operation you want to perform: ")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
choice = input("enter your choice 1/2/3/4:   ")

num_1 = int(input("enter first number: "))
num_2 = int(input("enter second number: "))


if choice == '1':
    print(num_1, "+", num_2, "=", add(num_1, num_2))

elif choice == '2':
    print(num_1, "-", num_2, "=", subtract(num_1, num_2))

elif choice == '3':
    print (num_1, "*", num_2, "=", multiply(num_1, num_2))

elif choice == '4':
    print(num_1, "/", num_2, "=", divide(num_1, num_2))
else:
    print(" this is invalid input")