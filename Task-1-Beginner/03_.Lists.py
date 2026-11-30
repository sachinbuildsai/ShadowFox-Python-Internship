 # Original Justice League
justice_league = [
     "Superman",
     "Batman",
     "Wonder Woman",
     "Flash",
     "Aquaman",
     "Green Lantern"
 ]
# Step 1: Count members
print("Step 1: Total members")
print(len(justice_league))

# Step 2: Add Batgirl and Nightwing
justice_league.extend(["Batgirl","Nightwing"])
print("Step 2: New members added:")
print(justice_league)

#Step 3: Move Wonder Woman to beginning
justice_league.remove("Wonder Woman")
justice_league.insert(0,"Wonder Woman")
print("Step 3: Wonder Woman is a leader")
print(justice_league)

#Step 4: Place Green Lantern between Aquaman and Flash
justice_league.remove("Flash")
Aquaman_index = justice_league.index("Aquaman")
justice_league.insert(Aquaman_index + 2,"Flash")
print("Step 4: Separate Aquaman and Flash")
print(justice_league)

#Step 5: Replace the existing team
justice_league = [
    "Cyborg",
    "Shazam",
    "Hawkgirl",
    "Martin Manhunter",
    "Green Arrow"
]
print("Step 5: New justice league")
print(justice_league)

#Step 6: Sort alphabetically
justice_league.sort()
print("Step 6: Sorted Justice League")
print(justice_league)

#Bonus: Find the new leader
print("New Leader:",justice_league[0])