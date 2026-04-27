'''Addison Price, Homework 7: Classes
Creates a class that represents a standard playing card'''
class Card:
    def __init__(self, rank, suit):
        '''Initializes a Card object with a given rank and suit. The input rank is
        an int from 1 to 13 and suit is a str ("d", "c", "h", or "s"); this method returns nothing.'''
        self.rank = rank
        self.suit = suit

    def get_rank(self):
        '''Returns the rank of the card instance as an int between 1 and 13. Takes no input and returns an integer.'''
        return self.rank

    def get_suit(self):
        '''Returns the suit of the card as a string ("d", "c", "h", or "s"). Takes no input and returns a string.'''
        return self.suit

    def bj_value(self):
        '''Returns the Blackjack value of the card, where Ace is 1, cards 2–10 are their face value,
        and Jack, Queen, and King are 10. Takes no input and returns an integer.'''
        if 11 <= self.rank <=13:
            return 10
        else:
            return self.rank

    def __repr__(self):
        '''Returns a string representation of the card in the format "Rank of Suit".
        Takes no input and returns a string.'''

        #dictionary that assigns a string to every integer card rank
        rankNames = {1: "Ace", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven",
                     8: "Eight", 9: "Nine", 10: "Ten", 11: "Jack", 12: "Queen", 13: "King"}

        #dictionary that assigns a full string name to every one letter card suit
        suits = {"d": "Diamonds", "h": "Hearts", "c": "Clubs", "s": "Spades"}

        suitName = suits[self.suit]
        rankName = rankNames[self.rank]

        return rankName + " of " + suitName
