import random
import os
import json
if os.path.exists("leaderboard.json"):
    with open("leaderboard.json", "r") as f:
        leaderboard = json.load(f)
else:
    leaderboard = []
wins = 0
losses = 0
points = 0
streak = 0
print("Welcom to guess the number game")
play_name = input("Enter Your name :  ")
while True:
    level = input("Choose your difficulty please (easy/medium/hard)").lower()
    if level == "easy":
        lives = 10
        max_num = 50
        reward = 10
    elif level == "medium":
        lives = 7
        max_num = 100
        reward = 20
    else:
        lives = 5
        max_num = 200
        reward = 30
    
    secret = random.randint(1, max_num)
    print(f"Guess a number fom 1 to {max_num} you have  {lives} left ")
    win_messages = ["🎉 Correct! Level up!", "👏 Nice one!", "💥 Boom! You nailed it!"]
    lose_messages = ["💀 Oops! You lost this round!", "😅 Better luck next time!", "🔥 Keep trying!"]
    high_messages = ["Too high! Try lower 😎", "Whoa, that's high! 🔥"]
    low_messages = ["Too low! Try higher 🚀", "Not enough! Go bigger 💪"]
    while lives > 0:
        try:
            guess = int(input("guess : "))
        except ValueError:
            print("please enter a valid number : ")
            continue
        if guess == secret:
            print(random.choice(win_messages))
            wins += 1
            streak += 1
            points += reward
            break

        else:
            lives -= 1
            if guess > secret:
                print(random.choice(high_messages),"Lives left", lives)
            else:
                print(random.choice(low_messages),"lives left", lives)
            if lives == 0:
                print(random.choice(lose_messages),"The number is : ", secret)
                losses +=1
                streak = 0
                points -= 5
    
    if points < 50:
        rank = "Bronze"
    elif points < 100:
        rank = "Silver"
    elif points < 200:
        rank = "Gold"
    else:
        rank = "Plat"
    
    print(f" Total wins {wins} / Total losses {losses} / Total streak {streak} / Total points {points} / Rank : {rank} ")
    
    found = False
    for i, entry in enumerate(leaderboard):
        if entry[0] == play_name:
            leaderboard[i] = (play_name, points)
            found = True
            break
    if not found:
        leaderboard.append((play_name, points))
    leaderboard.sort(key=lambda x: x[1], reverse=True)
    print(" === leaderboard === ")
    for i, (name, score) in enumerate(leaderboard[:5], start=1):
        print(f"{i}. {name} - {score} points")
    with open("leaderboard.json", "w") as f:
        json.dump(leaderboard, f, indent=4)
    play_again = input("Do you want to play again ? (yes/no) ").lower()
    if play_again != "yes":
        print("Thank you for playing")
        break
