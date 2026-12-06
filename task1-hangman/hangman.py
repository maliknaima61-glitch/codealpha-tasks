import random
# 1. Setup
words = ["python", "laptop", "coding", "github", "player"]
word = random.choice(words)
guessed =[] # letters the players already tried
wrong = 0 # how many wrong gusses
max_wrong =6 # limit

print("Welcom to Hangman!")
print("The word has", len(word), "letters.")
# 2. game loop
while wrong < max_wrong:
    display =""
    for letter in word:
        if letter in guessed:
            display += letter + ""
        else:
            display += "_"
            print("\nWord:", display)
            #check if player won
            if "_" not in display:
                print("you won! The word was" , word)
                break
            # Ask for letter
            guess = input("Guess a letter:").lower()
            #check the input
            if len(guess) != 1 or not guess.isalpha():
                print("Please type one letter only.")
            elif guess in guessed:
                print("You already tried that letter.")
            else:
                wrong += 1
                print("wrong! Tries left:", max_wrong -wrong)
                # 3. This runs only if the player lost
    else:
        print("\nGame over! The word was" , word)
