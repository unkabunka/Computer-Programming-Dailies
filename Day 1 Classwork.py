import random

#Function to pick a random player from a team
def pick_random(team):
    return random.choice(team)

print("Randomly selected player:", pick_random())