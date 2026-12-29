name = input("Enter Player's Name: ")
team = input("Enter Team Name: ")
play = int(input("Matches played: "))
win = int(input(" Matches won : "))
total=win*10
print("\n----PLAYER REPORT----")
print("Player: ",name)
print("Team: ",team)
print("Total Matches: ",play)
print("Matches Won: ",win)
print("Points Earned: ",total)
if play<=0:
    print("Invalid Match Count")
elif win>=5:
    print("Status: Tournament Winner")
elif win>=3:
    print("Status: Qualified for Final")
else:
    print("Status: Keep Practicing")