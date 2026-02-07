import random
from colorist import Color

def genDeck(deck):
    colours = ["R","Y","G","B"]
    types = [str(x) for x in range(0,10)]
    types += "R" , "S" , "+2"
    deck = ["WC", "WC", "WC", "WC", "+4", "+4", "+4", "+4"]
    for colour in colours:
        for type in types:
            card = colour + type
            if type != "0":
                deck += 2 * [card]
            else:
                deck.append(card)
    random.shuffle(deck)
    return deck

def dealCards(playerNum, deck, hands):
    for i in range(playerNum):
        for j in range(7):
            card = random.choice(deck)
            deck.remove(card)
            hands[i-1].append(card)
    return hands

def isWin(hands, win, playerNum):
    for i in range(playerNum):
        if len(hands[i]) == 0:
            win = True
    if win:
        return True
    return False

def takeCard(hand, deck, amount, hands):
    for i in range(amount):
        if deck == []:
            deck = redoDeck(hands, deck)
        card = random.choice(deck)
        deck.remove(card)
        hand.append(card)
    return hand

def validCard(card, current_card, current_colour):
    if card == "WC" or card == "+4" or card[0] == current_card[0] or card[1:] == current_card[1:] or card[1:] == current_colour:
        return True
    return False

def printHand(hand):
    for i, card in enumerate(hand):
        if card[0] == "Y":
            print(f"{i}) {Color.YELLOW}{card}{Color.OFF}")
        elif card[0] == "G":
            print(f"{i}) {Color.GREEN}{card}{Color.OFF}")
        elif card[0] == "R":
            print(f"{i}) {Color.RED}{card}{Color.OFF}")
        elif card[0] == "B":
            print(f"{i}) {Color.BLUE}{card}{Color.OFF}")
        else:
            print(f"{i}) {card}")
    return

def printCard(current_card):
    if current_card[0] == "Y":
        print(f"current card: {Color.YELLOW}{current_card}{Color.OFF}")
    elif current_card[0] == "G":
        print(f"current card: {Color.GREEN}{current_card}{Color.OFF}")
    elif current_card[0] == "R":
        print(f"current card: {Color.RED}{current_card}{Color.OFF}")
    elif current_card[0] == "B":
        print(f"current card: {Color.BLUE}{current_card}{Color.OFF}")
    else:
        print(f"{current_card}")
    return

def SearchForAddCard(hand):
    for card in hand:
        if card == "+4" or card[-2:] == "+2":
            return True
    return False

def redoDeck(hands, deck):
    genDeck(deck)
    for player in hands:
        for card in player:
            deck.remove(card)
    random.shuffle(deck)
    return deck

def chooseColour(colour_choice):
    if colour_choice == "1":
        return "Y"
    elif colour_choice == "2":
        return "G"
    elif colour_choice == "3":
        return "R"
    return "B"


def main():
    playerNum = int(input("enter number of players: "))
    deck = []
    hands = [[] for x in range(playerNum)]
    turn = 1
    stack = 1
    rev = False
    win = False
    deck = genDeck(deck)
    hands = dealCards(playerNum, deck, hands)
    current_card = random.choice(deck)
    deck.remove(current_card)
    current_colour = ""

    while not isWin(hands, win, playerNum):
        print("--------------------------------------------------------------")
        printCard(current_card)
        print(f"player {turn}'s turn")
        print(hands[turn-1])
    #if no + cards automatically takes
        if stack > 1 and not SearchForAddCard(hands[turn - 1]):
            print(f"taking {stack} cards")
            takeCard(hands[turn-1], deck, stack-1, hands)
            stack = 1
            printHand(hands[turn-1])
            if deck == []:
                deck = redoDeck(hands, deck)
    #normal actions
        else:
            choice = int(input("1)place card 2)take card: "))
    #placing
            if choice == 1:
                printHand(hands[turn-1])
                card_choice = int(input("enter card choice: "))
                while card_choice > len(hands[turn-1]) or not validCard(hands[turn-1][card_choice], current_card, current_colour):
                    card_choice = int(input("invalid, enter card choice: "))
                current_card = hands[turn-1][card_choice]
                hands[turn-1].pop(card_choice)
    #special cards (skip, reverse, +4, wild card)
                if current_card[1:] == "S":
                    turn += 1
                elif current_card[1:] == "R":
                    if playerNum == 2:
                        turn += 1
                    else:
                        rev = True
                elif current_card[1:] == "+2":
                    stack += 2
                elif current_card == "+4":
                    stack += 4
                    colour_choice = int(input("choose a colour 1)yellow 2)green 3)red 4)blue: "))
                    while colour_choice < 1 or colour_choice > 4:
                        colour_choice = int(input("invalid, choose a colour 1)yellow 2)green 3)red 4)blue: "))
                    current_colour = chooseColour(colour_choice)
                elif current_card == "WC":
                    colour_choice = int(input("choose a colour 1)yellow 2)green 3)red 4)blue: "))
                    while colour_choice < 1 or colour_choice > 4:
                        colour_choice = int(input("invalid, choose a colour 1)yellow 2)green 3)red 4)blue: "))
                        current_colour = chooseColour(colour_choice)
    #taking
            else:
                takeCard(hands[turn], deck, stack, hands)
                printHand(hands[turn-1])
                stack = 1
    #turn count
        if rev:
            if turn == playerNum:
                turn = 1
            else:
                turn -= 1
        else:
            if turn == playerNum:
                turn = 1
            else:
                turn += 1
        if deck == []:
            deck = redoDeck(hands, deck)

    for i in range(playerNum):
        if i == turn-1:
            print(f"player {turn-1} wins!")

if __name__ == "__main__":
    main()
