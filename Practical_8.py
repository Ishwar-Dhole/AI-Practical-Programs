
# Group B - Assignment 4: Intelligent Number Guessing Agent

low = 1
high = 10
attempts = 0

print("Think of a number between 1 and 10.")
print("I will try to guess it!")

while low <= high:

    guess = (low + high) // 2

    attempts += 1

    print("My guess is:", guess)

    feedback = input("Higher, Lower or Correct? ").lower().strip()

    if feedback == "higher":
        low = guess + 1

    elif feedback == "lower":
        high = guess - 1

    elif feedback == "correct":
        print("Correct number:", guess)
        print("Total attempts:", attempts)
        break

    else:
        print("Please enter Higher, Lower or Correct.")
        attempts -= 1

else:
    print("No number left. Please check the feedback.")


# ## B4: Number guessing agent

# *Idea:* binary search. Guess the middle and discard half the range.

# *Code:*
# - low and high hold the possible range, and // is integer division.
# - "higher" sets low = guess + 1. "lower" sets high = guess - 1.
# - Invalid input is not counted.
# - The while ... else part runs only if the range becomes empty without a break, meaning the feedback was inconsistent.

# *Output:* for 7, the guesses are 5, 8, 6, 7.

# *Viva:*
# - Time complexity? O(log n).
# - Maximum guesses? 4 for 1 to 10, and 7 for 1 to 100.
# - Why is it an agent? It acts (guesses), perceives (your feedback) and updates its internal state (the range).