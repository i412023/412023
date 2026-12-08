import random

SUITS = ("梅花", "方塊", "紅心", "黑桃")
RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")

def createDeck() -> list:
    return list(range(52))

def formatCard(card: int) -> str:
    suit = card // 13
    rank = card % 13
    return f"{SUITS[suit]}{RANKS[rank]}"

def shuffleDeck(deck: list) -> None:
    random.shuffle(deck)

def compareCards(playerCard: int, computerCard: int) -> int:
    playerRank = playerCard % 13
    computerRank = computerCard % 13

    if playerRank != computerRank:
        if playerRank > computerRank:
            return 1
        else:
            return -1

    playerSuit = playerCard // 13
    computerSuit = computerCard // 13

    if playerSuit != computerSuit:
        if playerSuit > computerSuit:
            return 1
        else:
            return -1

    return 0

def showAllCards(deck: list) -> None:
    for card in deck:
        print(formatCard(card), end=" ")
    print()

def main():
    deck = createDeck()
    shuffleDeck(deck)

    cardsLeft = len(deck)

    playerWins = 0
    computerWins = 0
    draws = 0

    print("=== 撲克牌比大小 ===")
    print("排底共有 52 張牌，每張牌抽出後不會放回。")

    while cardsLeft >= 2:
        userInput = input("\n請按 Enter 從牌底抽牌，或輸入 0 離開：")
        if userInput == "0":
            break
        if userInput != "":
            print("輸入錯誤，請按 Enter 抽牌或輸入 0 離開。")
            continue

        playerCard = deck[len(deck) - cardsLeft]
        computerCard = deck[len(deck) - cardsLeft + 1]
        cardsLeft -=2

        result = compareCards(playerCard, computerCard)

        print(f"玩家抽到：{formatCard(playerCard)}")
        print(f"電腦抽到：{formatCard(computerCard)}")

        if result > 0:
            playerWins +=1
            print("結果：玩家勝利")
        elif result < 0:
            computerWins +=1
            print("結果：電腦勝利")
        else:
            draws += 1
            print("結果：平手")
        print(f"牌底剩餘：{cardsLeft} 張")

    if cardsLeft < 2:
        print("\n牌底不足兩張，無法再進行一回合。")
    print(f"遊戲結束！玩家 {playerWins} 勝、電腦 {computerWins} 勝、平手 {draws} 次。")


if __name__ == "__main__":
    main()