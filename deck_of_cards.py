import random


class Card:
    def __init__(self, suit, value, color, deck=None):
        self.suit = suit
        self.value = value
        self.color = color
        self.deck = deck

    @property
    def name(self):
        names = {1: "Ace", 11: "Jack", 12: "Queen", 13: "King"}
        return names.get(self.value, str(self.value))

    def show(self):
        print(f"{self.name} of {self.suit} ({self.color})")

    def discard(self):
        if self.deck is not None:
            self.deck.discard(self)


class Deck:
    def __init__(self):
        self.cards = []
        self.discard_pile = []
        self.add_card()

    def add_card(self):
        """Populate the deck with a standard set of 52 cards."""
        suits = [
            ("Spades", "Black"),
            ("Clubs", "Black"),
            ("Hearts", "Red"),
            ("Diamonds", "Red"),
        ]
        for suit, color in suits:
            for value in range(1, 14):
                card = Card(suit=suit, value=value, color=color, deck=self)
                self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self):
        """Draw the first card from the deck (if any) and return it."""
        if not self.cards:
            return None
        return self.cards.pop(0)

    def discard(self, card):
        """Add a card to the discard pile."""
        self.discard_pile.append(card)

    def draw_hand(self, size=7):
        """Draw `size` cards and return them in a new Hand."""
        hand = Hand(deck=self)
        for _ in range(size):
            card = self.draw()
            if card is None:
                break
            hand.cards.append(card)
        return hand


class Hand:
    def __init__(self, deck):
        self.deck = deck
        self.cards = []

    def draw(self):
        """Draw a card from the hand's deck into the hand."""
        card = self.deck.draw()
        if card is not None:
            self.cards.append(card)
        return card

    def show(self):
        for card in self.cards:
            card.show()

    def discard_random(self):
        """Discard a random card from the hand to the deck's discard pile."""
        if not self.cards:
            return None
        index = random.randrange(len(self.cards))
        card = self.cards.pop(index)
        self.deck.discard(card)
        return card

    def discard(self, index):
        """Discard the card at the given index from the hand."""
        if 0 <= index < len(self.cards):
            card = self.cards.pop(index)
            self.deck.discard(card)
            return card
        return None


if __name__ == "__main__":
    #demo#
    deck = Deck()
    deck.shuffle()

    print("Shuffled deck created. Drawing a hand of 7 cards...\n")
    hand = deck.draw_hand()

    print("Your hand:")
    hand.show()

    print("\nDiscarding a random card from your hand...")
    discarded = hand.discard_random()
    if discarded:
        print("Discarded:", end=" ")
        discarded.show()

    print("\nRemaining cards in hand:")
    hand.show()

    print("\nCards in discard pile:")
    for c in deck.discard_pile:
        c.show()
