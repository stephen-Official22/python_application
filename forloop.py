rows = int(input ( " enter the number of row: "))
columns = int(input ( " enter the number of columns: "))
symbols  = input ( " enter symbols to use: ")

for x in range(rows):
    for y in range(columns):
        print(symbols, end="")
    print()
