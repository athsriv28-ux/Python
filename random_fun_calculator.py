import random
import math

print("=== RANDOM FUN CALCULATOR ===")

lucky_no = random.randint(1, 10)
print(f"\nYour lucky number for today is, {lucky_no}!")

fun_choices = ["Play a game", "Solve a puzzle", "Read a book", "Draw a picture"]
random_activity = random.choice(fun_choices)
print(f"Your fun activity for today is, {random_activity}")

print("\n< Number Guessing Game >")
print("\nGuess the secret number from 1 to 5!")

secret_no = random.randint(1, 5)

while True:
        guess = int(input("\nEnter your guess: "))
        if guess == secret_no:
            print("You are correct!")
            print("The secret number was indeed", secret_no)
            break
        else:
            print("Your guess was incorrect. Try again.")
        
print("\n< Math Fun >")
        
dec_no = float(input("\nEnter a decimal value: "))
print("Ceiling value: ", math.ceil(dec_no))
print("Floor value: ", math.floor(dec_no))
        
num1 = float(input("\nEnter a number: "))
num2 = float(input("Now enter a number with the opposite sign: "))
print("Copy sign result: ", math.copysign(num1, num2))
        
num_fabs = float(input("\nEnter a number to find its absolute value: "))
print("Absolute value result: ", math.fabs(num_fabs))
        
num1_gcd = int(input("\nEnter the first integral value for HCF: "))
num2_gcd = int(input("Enter the second integral value for HCF: "))
print("Highest common factor result: ", math.gcd(num1_gcd, num2_gcd))

print("\n=== FUN CALCULATOR SUMMARY ===")
print("\nLucky Number:", lucky_no)
print("Random Activity:", random_activity)
print("Secret Number:", secret_no)
print("==================================")






