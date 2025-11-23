# To find factors of user input

# goes from 1 to number and checks if I divide the number. If yes its a factor
def print_factors(number):
    print("The factors of",number, "are:")
    for i in range(1, number+1):
        if number % i == 0:
            print(i)

# Taking input from the uer
number = int(input("Enter your number to find its factors:"))

# Calling our function
print_factors(number)