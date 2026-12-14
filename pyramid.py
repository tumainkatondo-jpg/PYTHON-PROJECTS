# pyramid program
# nested for loop
rows = int(input("Enter number of rows :"))

for i in range(1, rows+ 1 ):
    for space in range(1, rows- i +1):
        print (end=' ')
    for star in range(1, i+1):
        print('*', end=' ')
    print (' ')



# multiplication string
rows = int(input("Number of rows: "))

for i in range(1, rows + 1):
    spaces = " " * (rows - i)
    stars = "*" * (2 * i - 1)
    print(spaces + stars)