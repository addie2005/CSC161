'''hw7 example written by Prof Fitzgerald
Feel free to use as a starting point for hw8'''

#for use in the card class
cards = ["Ace", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Jack", "Queen", "King"]
suits = {"d":"Diamonds", "c":"Clubs", "h":"Hearts", "s":"Spades"}


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
    
    def get_rank(self):
        return self.rank
    
    def get_suit(self):
        return self.suit
        
    def bj_value(self):
        if(self.rank > 10):
            return 10
        else:
            return self.rank
            
    def __repr__(self):
        return cards[self.rank-1] + " of " + suits[self.suit]