def game():
    score=int(input("Enter your game score"))
    return score
def update_highscore():
    score=game()
    try:
        with open("./7/history.txt","r") as f:
            content = f.read().strip()
            if content == "":
                highscore=0
            else:
                highscore=int(content)
    except FileNotFoundError:
        highscore=0
    if score>highscore:
        print("congratulation! New High Score")
        with open("./7/history.txt","w") as f:
            f.write(str(score))
    else:
        print("your score:",score,"|current high score",highscore)
update_highscore()
