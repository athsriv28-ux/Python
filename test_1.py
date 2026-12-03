print("< Guess the Number Game >")
code = 27
attempt_no = 1

while attempt_no <= 5:
    guess = int(input("Guess: "))
    
    if guess == 27:
        print("Your guess is correct!")
    elif guess >= 0 and guess <= 10:
        print("Sorry you are incorrect.\nHint: Warm")
    elif guess >= 11 and guess < 27:
        print("Sorry you are incorrect.\nHint: Hot")
    
    

