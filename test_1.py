print("< Guess the Number Game >")
print("\nI have a secret number between 0 and 50.")
print("You have 5 attempts to guess it.")
print("After each wrong attempt I will give you a hint.")

code = 27
attempt_no = 1
total_attempts = 5

while attempt_no <= total_attempts:

    guess = int(input(f"\nAttempt {attempt_no}: "))

    if guess == code:
        print("\nYOUR GUESS IS CORRECT!")
        print(f"You guessed it in {attempt_no} attempt(s)!")
        print("GOOD JOB!!")
        break

    elif guess >= 0 and guess <= 10:
        print("Sorry you are incorrect.\nHint: Cold")
        print("You are very far away.")

    elif guess >= 11 and guess < 20:
        print("Sorry you are incorrect.\nHint: Warm")
        print("Still quite a distace to go.")

    elif guess >= 20 and guess < 27:
        print("Sorry you are incorrect.\nHint: Hot")
        print("Very close.")

    elif guess > 27 and guess <= 30:
        print("Sorry you are incorrect.\nHint: Hot")
        print("Very close.")

    elif guess >= 31 and guess <= 40:
        print("Sorry you are incorrect.\nHint: Warm")
        print("Still quite a distace to go.")

    elif guess >= 41 and guess <= 50:
        print("Sorry you are incorrect.\nHint: Cold")
        print("You are very far away.")

    else:
        print("Invalid input. Please try again.")
        continue

    attempt_no += 1
    lives = total_attempts - attempt_no + 1

    print("Lives left:", lives * "*")

else:
    print("\n=== GAME OVER ===")
    print("You are out of lives.")
    print("The secret number was:", code)
    print("Better luck next time!")



    
    
    

