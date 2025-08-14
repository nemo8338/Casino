# Overview: play texas holdem
# Needed Functions:
# - Display cards (done)
# - Shuffle cards (done)
# - Check hand (done)

import random
import os

class Card():
    def __init__(self, value: int, suit: str):
        self.value = value
        self.suit = suit

    def __str__(self):
        return f"{self.face_value} of {self.suit}"

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, value: int):
        if value < 0 or value > 13:
            raise ValueError("Invalid card value")
        self._value = value
        match value:
            case 0:
                self._face_value = " "
            case 1:
                self._face_value = "A"
            case 11:
                self._face_value = "J"
            case 12:
                self._face_value = "Q"
            case 13:
                self._face_value = "K"
            case _:
                self._face_value = str(value)

    @property
    def suit(self):
        return self._suit

    @suit.setter
    def suit(self, suit: str):
        if suit not in ["♥️", "♦️", "♠️", "♣️", " "]:
            raise ValueError("Invalid suit")
        self._suit = suit

    @property
    def face_value(self):
        return self._face_value



class Deck():
    def __init__(self, cards: list = []):
        self.cards = cards

    def __str__(self):
        string = f""
        for card in self.cards:
            string = string + card.__str__() + f" , "
        return string

    @property
    def cards(self):
        return self._cards

    @cards.setter
    def cards(self, cards: list):
        self._cards = cards
        if not cards:
            for suit in ["♥️", "♦️", "♠️", "♣️"]:
                for value in range(1,14):
                    self._cards.append(Card(value, suit))

    def shuffle(self):
        random.shuffle(self.cards)

    # Returns the highest value in a flush, or zero if none exists
    def flush(self):
        high = 0
        ace = False
        for card in self.cards:
            if card.value == 1:
                    ace = True
            high = max(high, card.value)
            if not self.cards[0].suit == card.suit:
                return 0
        if ace:
            return 1
        return high


    # Returns the highest value or zero if none exists
    def matching(self, matches: int, many: int=1):
        values = []
        found_values = []
        count = 0
        for card in self.cards:
            values.append(card.value)
        for value in values:
            if values.count(value) == matches and value not in found_values:
                found_values.append(value)
                count += 1
        if count == many and many == 1:
            return max(found_values)
        elif count == many:
            return sorted(found_values)
        return 0


    def straight(self):
        if len(self.cards) < 3:
            return 0
        values = []
        for card in self.cards:
            values.append(card.value)
        values = sorted(values)

        # check for straight with high ace
        i = len(self.cards) - 1
        if values[0] == 1 and values[len(values) - 1] == 13:
            while i > 1:
                if not values[i] - 1 == values[i-1]:
                    return 0
                i -= 1
            return 1

        # check normal straights
        while i > 0:
                if not values[i] - 1 == values[i-1]:
                    return 0
                i -= 1
        return max(values)


def main():

    deck = Deck()
    bankroll = 100

    while True:

        player, dealer, common = get_game_cards(deck)
        player_deck = Deck(player)
        dealer_deck = Deck(dealer)
        common_deck = Deck(common)

        wager = 0

        player_score = (0, 0)
        dealer_score = (0, 0)
        # Determine winner
        # check player score
        for hand in build_hand(player_deck.cards, common_deck.cards):
            if compare_score(check_hand(hand), player_score):
                player_score = compare_score(check_hand(hand), player_score)
        # check dealer score
        for hand in build_hand(dealer_deck.cards, common_deck.cards):
            if compare_score(check_hand(hand), dealer_score):
                dealer_score = compare_score(check_hand(hand), dealer_score)

        for round in range(4):
            if not round == 0:
                print(f"Current wager: ${wager}")
            wager, bankroll = get_wager(wager, bankroll, round)
            os.system("cls" if os.name == "nt" else "clear")
            print(f"Round {round}")
            print("----------------")
            # Print dealer cards on round 2
            if round == 3:
                print("Dealer's hand")
                for i in display_cards(dealer_deck.cards):
                    print(i, end="")

            # Print commond cards
            print("Common cards")
            for i in display_common(common_deck.cards, round):
                print(i, end="")

            # Print user's hand
            print("Your hand")
            for i in display_cards(player_deck.cards):
                print(i, end="")

            # Print end message
            if round == 3:
                if compare_score(player_score, dealer_score) == dealer_score:
                    print(f"You lost. " + interpret_score(player_score, dealer_score))
                elif compare_score(player_score, dealer_score) == player_score:
                    print(f"You won {wager * 2}. " + interpret_score(player_score, dealer_score))
                    bankroll += wager * 2
                else:
                    print(f"Push.")

        print(f"Bankroll: ${bankroll}")

        while True:
            play_again = input("Play again? (y/n) ")
            if play_again == "y" or play_again == "n":
                break

        if play_again == "n":
            break




def display_cards(cards: list[Card]):
    # Print first row of all cards
    for card in cards:
        if card.value == 10:
            yield f"|{card.face_value}  |  "
        else:
            yield f"|{card.face_value}   |  "
    yield "\n"
    # Print second row of all cards
    for card in cards:
        yield f"| {card.suit}  |  "
    yield "\n"
    # Print third row of all cards
    for card in cards:
        if card.value == 10:
            yield f"|  {card.face_value}|  "
        else:
            yield f"|   {card.face_value}|  "
    yield "\n"



def get_game_cards(deck: Deck):
    deck.shuffle()
    player_hand = deck.cards[:2]
    dealer_hand = deck.cards[2:4]
    common_cards = deck.cards[4:9]
    return player_hand, dealer_hand, common_cards



def display_common(cards: list[Card], round: int):
    common = cards[:3 + round]
    for i in range(2 - round):
        common.append(Card(0," "))
    return display_cards(common)



def get_wager(wager: int, bankroll: int, round: int):
    print(f"Your current bankroll is: ${bankroll}")
    if round == 0:
        while True:
            try:
                wager = int(input("Place your wager: $"))
            except ValueError:
                continue
            if wager > 0:
                break
        bankroll -= wager
    else:
        while True:
            try:
                current_wager = int(input("Increase wager by: $"))
            except:
                continue
            if current_wager >= 0:
                break
        wager += current_wager
        bankroll -= current_wager
    return wager, bankroll



def build_hand(player: list[Card], common: list[Card]):
    i = 0
    hand = player + common[:3]
    possible_hands = [Deck(common)]
    idx = 0
    while i <= 2:
        hand[2] = common[i]
        j = i + 1
        i += 1
        while j <= 3:
            hand[3] = common[j]
            k = j + 1
            j += 1
            while k <= 4:
                hand[4] = common[k]
                possible_hands.append(Deck(hand[:]))
                k += 1

    return possible_hands


def check_hand(hand: Deck):
    # 10-royal flush, 9-straight flush, 8-four of a kind, 7-full house, 6-flush,
    # 5-straight, 4-three of a kind, 3-two pair, 2-pair, 1-highcard
    if hand.flush() and hand.straight() and hand.straight() == 1:
        return (10, 1, highcard(hand))
    elif hand.flush() and hand.straight():
        return (9, hand.straight(), highcard(hand))
    elif hand.matching(4):
        return (8, hand.matching(4), highcard(hand))
    elif hand.matching(2) and hand.matching(3):
        return (7, hand.matching(3), hand.matching(2), highcard(hand))
    elif hand.flush():
        return (6, hand.flush(), highcard(hand))
    elif hand.straight():
        return (5, hand.straight(), highcard(hand))
    elif hand.matching(3):
        return (4, hand.matching(3), highcard(hand))
    elif hand.matching(2,2):
        if hand.matching(2,2)[0] == 1:
            return (3, hand.matching(2,2)[0], hand.matching(2,2)[1], highcard(hand))
        else:
            return (3, hand.matching(2,2)[1], hand.matching(2,2)[0], highcard(hand))
    elif hand.matching(2):
        return (2, hand.matching(2), highcard(hand))
    else:
        return (1, highcard(hand))


def highcard(hand: Deck):
    high = 0
    for card in hand.cards:
        if card.value == 1:
            return 1
        high = max(high, card.value)
    return high


def compare_score(score1: tuple, score2: tuple):
    if score1[0] > score2[0]:
        return score1
    elif score1[0] < score2[0]:
        return score2
    else:
        for i in range(1, len(score1)):
            if score1[i] == score2[i] and i == len(score1) - 1:
                return 0
            elif score1[i] == score2[i]:
                continue
            elif score1[i] == 1:
                return score1
            elif score2[i] == 1:
                return score2
            elif score1[i] > score2[i]:
                return score1
            elif score1[i] < score2[i]:
                return score2


def interpret_score(player_score: tuple, dealer_score: tuple):
    reference = {1:"highcard", 2:"pair", 3:"two pair", 4:"three of a kind",
                 5:"straight", 6:"flush", 7:"full house", 8:"four of a kind", 9:"straight flush",
                 10:"royal flush"
                 }
    player = [player_score[0]]
    dealer = [dealer_score[0]]

    for i in range(1, len(player_score)):
        match player_score[i]:
            case 1:
                player.append("Ace")
            case 11:
                player.append("Jack")
            case 12:
                player.append("Queen")
            case 13:
                player.append("King")
            case _:
                player.append(player_score[i])

    for i in range(1, len(dealer_score)):
        match dealer_score[i]:
            case 1:
                dealer.append("Ace")
            case 11:
                dealer.append("Jack")
            case 12:
                dealer.append("Queen")
            case 13:
                dealer.append("King")
            case _:
                dealer.append(dealer_score[i])

    match player[0]:
        case 1:
            player_detail = f" {player[1]}"
        case 2 | 4 | 8:
            player_detail = f" of {player[1]}s"
        case 3 | 7:
            player_detail = f" with {player[1]}s and {player[2]}s"
        case 5 | 6 | 9:
            player_detail = f" with the highest card being a {player[1]}"
        case 10:
            player_detail = ""

    match dealer[0]:
        case 1:
            dealer_detail = f" {dealer[1]}"
        case 2 | 4 | 8:
            dealer_detail = f" of {dealer[1]}s"
        case 3 | 7:
            dealer_detail = f" with {dealer[1]}s and {dealer[2]}s"
        case 5 | 6 | 9:
            dealer_detail = f" with the highest card being a {dealer[1]}"
        case 10:
            dealer_detail = ""

    if player == dealer:
        player_highcard = f" with a highcard of {player[-1]}"
        dealer_highcard = f" with a highcard of {dealer[-1]}"
    elif player[:-1] == dealer[:-1] and not player[0] == 1 and not dealer[0] == 1:
        player_highcard = f" with a determining highcard of {player[-1]}"
        dealer_highcard = f" with a determining highcard of {dealer[-1]}"
    else:
        player_highcard = ""
        dealer_highcard = ""



    return f"Your best hand was a {reference[player[0]]}{player_detail}{player_highcard}" + f", and the dealer's best hand was a {reference[dealer[0]]}{dealer_detail}{dealer_highcard}."




if __name__ == "__main__":
    main()
