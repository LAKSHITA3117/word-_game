import random
words = ["python", "developer", "algorithm", "machine"]
word = random.choice(words); guessed = set(); tries = 7
print("Guess the hidden word, one letter at a time!")
while tries:
    shown = " ".join(c if c in guessed else "_" for c in word)
    print(shown, "| tries:", tries)
    if "_" not in shown: print("You won!"); break
    g = input("Letter: ").lower().strip()
    if len(g) != 1 or not g.isalpha(): print("Enter one letter."); continue
    if g in guessed: print("Already guessed.")
    else:
        guessed.add(g)
        if g not in word: tries -= 1; print("Wrong!")
else: print("The word was", word)
