'''Addison Price, Homework 8: Data Collections
Using Card class, asks the user to enter many cards and adds them to a list.
Sorts and prints out the cards in order. Keeps track of
how many cards of each suit and rank were added.'''

# for use in the card class
cards = ["Ace", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Jack", "Queen", "King"]
suits = {"d": "Diamonds", "c": "Clubs", "h": "Hearts", "s": "Spades"}


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def get_rank(self):
        return self.rank

    def get_suit(self):
        return self.suit

    def bj_value(self):
        if (self.rank > 10):
            return 10
        else:
            return self.rank

    def __repr__(self):
        return cards[self.rank - 1] + " of " + suits[self.suit]

    def __lt__(self, other):
        # compare suits using ASCII values, since c<d<h<s is in alphabetical order
        if ord(self.suit) < ord(other.suit):
            return True
        elif ord(self.suit) > ord(other.suit):
            return False
        else:
            # same suit, so compare rank
            return self.rank < other.rank

def main():
    rank = 1
    deck = []
    cardDict = {"c": [0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                "d": [0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                "h": [0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                "s": [0,0,0,0,0,0,0,0,0,0,0,0,0,0]}

    while True:
        rank = int(input("Enter rank, or 0 to stop: "))
        if rank == 0:
            break
        else:
            suit = input("Enter suit: ")
            card = Card(rank, suit)
            deck.append(card)
            cardDict[suit][rank] += 1

    deck.sort()
    print()
    print("Your sorted cards are")
    for card in deck:
        print(card)

    print()
    print("The total number of cards of each rank are")
    print("Clubs:", cardDict["c"])
    print("Diamonds:", cardDict["d"])
    print("Hearts:", cardDict["h"])
    print("Spades:", cardDict["s"])

main()