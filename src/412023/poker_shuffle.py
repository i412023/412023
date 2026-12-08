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

deck = createDeck()

def showAllCards(deck: list) -> None:
    for card in deck:
        print(formatCard(card), end=" ")
    print()

print("=== 撲克牌洗牌程式 ===")
print("洗牌前：")
showAllCards(deck)

shuffleDeck(deck)

print("\n洗牌後：")
showAllCards(deck)