#To design and implement a simple reflex agent for the Vacuum Cleaner World using Python and analyze the rationality of its actions.

rooms = {"A": "Dirty", "B": "Dirty"}  # Environment conditions
location = "A"                        # Agent starts in Room A
cleaned = 0                            # Number of cleaning actions
 
# Observe and act four times
for step in range(1, 5):
    status = rooms[location]           # Sense the current room
    if status == "Dirty":              # Condition-action rule 1
        action = "SUCK"
        rooms[location] = "Clean"      # Cleaning changes environment
        cleaned += 1
    elif location == "A":              # Condition-action rule 2
        action = "RIGHT"
        location = "B"
    else:                              # Condition-action rule 3
        action = "LEFT"
        location = "A"
    print("Step", step, "- Action:", action)
 
print("Final rooms:", rooms)
print("Rooms cleaned:", cleaned)


# ## A1: Simple reflex vacuum cleaner

# *Idea:* act only on the current percept (where am I, is it dirty?), with no memory of the past.

# *Code:*
# - rooms is the environment, location is the agent's position and cleaned counts cleanings.
# - The loop runs 4 times (range(1, 5) gives 1 to 4).
# - If the room is dirty, SUCK. Otherwise move RIGHT from A, or LEFT from B.

# *Output:* SUCK, RIGHT, SUCK, LEFT. Both rooms end up clean.

# *Viva:*
# - Why is it a simple reflex agent? It uses condition-action rules on the current percept only.
# - Limitation? It keeps moving even after both rooms are clean, because it remembers nothing.
# - Is cleaned memory? No. It is only a counter and never affects a decision.
# - If it starts in B? SUCK, LEFT, SUCK, RIGHT.