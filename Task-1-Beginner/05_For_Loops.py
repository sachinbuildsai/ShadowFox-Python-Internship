 #Q1: Dice Rolling Simulator
import random
total_rolls = 20
count_six = 0 
count_one = 0
two_sixes = 0
previous_roll = 0
print("Dice Rolling Results:")
for i in range(total_rolls):
    roll = random.randint(1,6)
print("Roll",i+1,":",roll)
if roll == 6:
    count_six += 1
if roll == 1:
    count_one += 1
    if roll == 6 and previous_roll == 6:
     two_sixes += 1
previous_roll = roll    
print("Final Statistics")
print("Total times rolled 6:",count_one)
print("Two 6s in a row:",two_sixes)

#Q2: Workout Routine
total_jumping_jacks = 100
completed = 0

for i in range(10):

    completed += 10

    print("You completed", completed, "Jumping Jacks.")

    if completed == total_jumping_jacks:
        print("Congratulations! You completed the workout!")
        break

    tired = input("Are you tired? (yes/no): ").strip().lower()

    if tired == "yes" or tired == "y":

        skip = input("Do you want to skip the remaining sets? (yes/no): ").strip().lower()

        if skip == "yes" or skip == "y":
            break

    remaining = total_jumping_jacks - completed
    print("Jumping jacks remaining:", remaining)

print("You completed a total of", completed, "jumping jacks.")
