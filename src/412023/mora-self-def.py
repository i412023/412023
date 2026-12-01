import random

def getComputerChoice():
    number = random.randint(1, 3)
    if number == 1:
        return "剪刀"
    if number == 2:
        return "石頭"
    return "布"

def getWinner(playerChoice: str, computerChoice: str) -> str:
    if playerChoice == computerChoice:
        return "平手"

    if(
        (playerChoice == "剪刀" and computerChoice == "布")
        or (playerChoice == "石頭" and computerChoice == "剪刀")
        or (playerChoice == "布" and computerChoice == "石頭")
    ):
        return "玩家勝利"
    return "電腦勝利"

playerWins = 0
computerWins = 0
draws = 0

print("猜拳小遊戲")

while True:
    print("1. 剪刀")
    print("2. 石頭")
    print("3. 布")

    userInput = input("請選擇 1, 2, 3，或輸入 q 離開：")

    if userInput.lower() == "q":
        break
    if userInput == "1":
        playerChoice = "剪刀"
    elif userInput == "2":
        playerChoice = "石頭"
    elif playerChoice == "3":
        playerChoice = "布"
    else:
        print("輸入錯誤，請重新選擇。")
        continue

    computerChoice = getComputerChoice()
    result = getWinner(playerChoice, computerChoice)

    if result == "玩家勝利":
        playerWins +=1
    elif result == "電腦勝利":
        computerWins +=1
    else:
        draws += 1

    print(f"你出： {playerChoice}")
    print(f"電腦出： {computerChoice}")
    print(f"結果： {result}")

print(
    f"遊戲結束！玩家 {playerWins} 勝、"
    f"電腦 {computerWins} 勝、平手 {draws} 次。"
)