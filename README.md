# Texas Hold'em
## Video Demo:  https://youtu.be/2LplTJ9NZfQ
## Description:
Enables the user to play Texas Hold'em through the terminal. The user starts with a bankroll of $100 and is prompted to make an initial wager. This wager must be a positive integer. The user is then showed their hand and the first three common cards, and prompted to increase their wager. It is not required to increase the wager, but the input must be a non-negative integer. After the user's input the game continues, revealing one of the common cards, and again prompting to increase the wager. After the last card is shown the user has one last opportunity to raise their wager before finally the dealer's hand is shown and a winner is determined based on the highest possible hand. The user is prompted on if they would like to play again, with any winnings being added to the bankroll.

## Classes:
### Card:
#### Description:
Objects in this class mimic a standard playing card.
#### Initializing:
A card is initialized with a `value` and `suit`. A card `value` should be between 0 and 13 inclusive, where 1 corresponds to an Ace, 2-10 correspond to the numbered cards, 11 corresponds to Jack, 12 to Queen, and 13 to King, with 0 being a blank card, existing to help represent face down cards. A card `suit` should be either a :spades:, :hearts:, :diamonds:, :clubs:, or " " as a string, where " " is representative of a face down card.

#### Additional Properties:
Cards also have an additional property `face_value` which is automatically set and updated through the `value` setter. This is a string of what you would expect to actually see on the card, i.e. a card with `value=13` would have `face_value="K"`.

### Deck:
#### Description:
Objects in this class are a list of card objects. This can be used to represent a deck of cards, or at other times in this program a hand of cards.
#### Initializing:
A deck is initialized by either passing it a specific list of card objects, or if left blank, the deck will fill itself with a standard 52 card deck.
#### Shuffle:
Randomly shuffles the cards in the deck.
#### Flush:
Checks if the deck is a flush (all cards are the same suit), and returns the highest value or zero if none exists.
#### Matching:
Given integers `matches` and `many`, searches the deck for if there is `matches` many cards of the same value, and `many` such occurences. I.e. deck.matching(2,1) will check the deck for a pair, whereas deck.matching(3,2) will check the deck for two different instances of a three of a kind. If `many=1`, the return is the value of the cards or zero if none is found. If `many > 1` the return is a sorted list of values that met the criteria.
Important to note, deck.matching(2,1) will return 0 if two different pairs are found.
#### Straight:
Checks if the deck is a straight (card values are sequential, with the potential for Ace to be either 1 or 14), and returns the highest value or zero if none exist.

## Functions:
### main:
Contains the main loop for the program, where the player is allowed to continue playing so long as they respond "y" when prompted at the end of each hand. Note, the player is allowed to have a negative bankroll. It seemed more fun to allow them to try to climb out of the negative if they found themselves there rather than just ending the program on them.
### display_cards:
Given a list of cards, this function prints to the terminal ASCII art of those cards.
### get_game_cards:
Given a deck, shuffles it, and from the first nine cards returns three decks: `player_hand` and `dealer_hand` with two cards each, and `common_cards` with five cards.
### display_common:
Similar to display_cards but designed specifically for displaying the common cards. This function additionally takes the `round` as input, and will display three cards with two blanks for round 0, four cards with one blank for round 1, and all five cards for round 2.
### get_wager:
Given the current `wager`, `bankroll`, and `round`, the function will prompt the user to either place their initial bet, or and subsequent bets. Will only allow the user to input non-negative integers.
### build_hand:
Given a two card deck and five card deck, presumably the player or dealer for the first, and the common cards for the second, this function returns a list of all possible hands (deck objects) that are possible by either using all five common cards, or some combination of the two cards from the first deck and three from the second.
### check_hand:
Given a hand, returns a tuple of length either 2, 3, or 4 representing the score of that hand. Tuples are formatted as follows:\
**First value:** represents the type of hand (10-royal flush, 9-straight flush, 8-four of a kind, 7-full house, 6-flush, 5-straight, 4-three of a kind, 3-two pair, 2-pair, 1-highcard)\
**Middle values:** either zero, one, or two values representing the highest card of that particular hand. Some hands have multiple values of interest, for example a two pair.\
**Last value:** represents the highest card in that hand, where Ace is highest, and all else is by card `value`.\
Examples:
- a straight with the highest value being a Queen would be represented as (5, 12, 12)
- a three of a kind of sevens with the highest card in the hand being a nine would be represented as (4, 7, 9)
- a full house of sixes and twos would be represented as (7, 6, 2, 6)
- a hand where the cards form nothing, but with highcard King would be represented as (1, 13)
### highcard:
Given a deck, returns the highest card, where an Ace will always be highest.
### compare_score:
Given two score tuples (from check_hand) comes them and returns the higher score tuple. In the event of a tie, returns 0.
### interpret_score:
Given two score tuples (the player's and dealer's), returns an f string stating the player's best hand and dealer's best hand based on the tuples.
## Design Notes:
Miscellaneous notes about the design.
- Cards were initially tuples instead of objects, and perhaps might still be better that way for memory, but I decided to make them objects for practice.
- Initially the flush, matching, and straight functions were standalone, but I later found it more convenient to have a deck itself know if it had any special value, especially once I began thinking about player hands as being deck objects.
- The build_hand function initially gave me significant trouble because I was adding a reference to the possible_hands list instead of the value itself.
- In hindsight, it may have been better to move the check_hand function to be an instance function for Deck. I could do this, and may someday, but for now I am content with it.
