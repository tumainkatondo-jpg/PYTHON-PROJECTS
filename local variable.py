
# explain local variable that are used inside a function
# sum is the local variable that stores the result of addition between x and y

def add (x,y):
    total = x + y
    return total
result = add(7,4)
print(add(5,7))
print(result)

# when print total is will result an error of that total is not defined because total is the local variable
# it is known only inside the function and it exist only when the function run and deleted when the function terminates"""
# to stor the result of a function you need to store it in a global  variable like that result