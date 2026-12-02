data = {'B': 8, 'KiB': 8192, 'MiB': 8388608, 'GiB': 8589934592, 'TiB': 8796093022208}

value = float(input("Enter the num of size (without type): "))
print("Supported types of size: B, KiB, MiB, GiB, TiB.")
value_type = input("Enter the type of size: ")
value_final = input("Enter the end type: ")

def calc():
    b = (value * data[value_type])
    output = (b / data[value_final])
    print(f"There are {output}{value_final} in {value}{value_type}")

def result():
    if value_type not in data and value_final not in data:
        print("Error 0: Uncurrect type of size!")
    elif value_type not in data:
        print("Error 0: Uncorrect type of input size!")
    elif value_final not in data:
        print("Error 0: Uncorrect type of final size!")
    else: 
        calc()

result()
