from data_structures.referential_array import ArrayR
from player import Player
from card import CardColor, CardLabel, Card
from random_gen import RandomGen
from constants import Constants
from data_structures.stack_adt import ArrayStack
from data_structures.queue_adt import CircularQueue
from data_structures.array_sorted_list import ArraySortedList


class Game:
    """
    Game class to play the game
    """
    def __init__(self) -> None:
        """
        Constructor for the Game class

        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n + m + k) where n is the length of the RArray made with the queue (for players), m is the length of the RArray made with the stack and k is the length of the RArray made with the queue (for discard pile) as each line initliases a seperare refferential array, which will always have the complexity O(length of Array), meaning everytime the game is intilialised, it will iterate through each of them, making the best case time complexity O(n + m + k). (taking the constants at intialisation as a variables not constants).
            Worst Case Complexity: O(n + m + k) as stated above since this will have the same best and worst case scenario, the time complexities will be the same.
        """
        self.players = CircularQueue(Constants.MAX_PLAYERS) #O(n) - n = length of attached refferential array
        self.draw_pile = ArrayStack(Constants.DECK_SIZE) #O(m) - m = length of attached refferential array
        self.discard_pile = CircularQueue(Constants.DECK_SIZE) #O(k) - k = length of attached refferential array
        self.current_player = None #O(1)
        self.current_color = None #O(1)
        self.current_label = None #O(1)

    def generate_cards(self) -> ArrayR[Card]:
        """
        Method to generate the cards for the game

        Args:
            None

        Returns:
            ArrayR[Card]: The array of Card objects generated

        Complexity:
            Best Case Complexity: O(N) - Where N is the number of cards in the deck
            Worst Case Complexity: O(N) - Where N is the number of cards in the deck
        """
        list_of_cards: ArrayR[Card] = ArrayR(Constants.DECK_SIZE)
        idx: int = 0

        for color in CardColor:
            if color != CardColor.CRAZY:
                # Generate 4 sets of cards from 0 to 9 for each color
                for i in range(10):
                    list_of_cards[idx] = Card(color, CardLabel(i))
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel(i))
                    idx += 1

                # Generate 2 of each special card for each color
                for i in range(2):
                    list_of_cards[idx] = Card(color, CardLabel.SKIP)
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel.REVERSE)
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel.DRAW_TWO)
                    idx += 1
            else:
                # Generate the crazy and crazy draw 4 cards
                for i in range(4):
                    list_of_cards[idx] = Card(CardColor.CRAZY, CardLabel.CRAZY)
                    idx += 1
                    list_of_cards[idx] = Card(CardColor.CRAZY, CardLabel.DRAW_FOUR)
                    idx += 1

                # Randomly shuffle the cards
                RandomGen.random_shuffle(list_of_cards)

                return list_of_cards

    def initialise_game(self, players: ArrayR[Player]) -> None:
        """
        Method to initialise the game

        Args:
            players (ArrayR[Player]): The array of players

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n + m + kn), where n is the length of the player array, m is the number of cards in a deck and k the is number of cards at intitialisation of a game; a breakdown of why this is the case can be seen below
            Worst Case Complexity: O(n + m + kn(l + p)), where n is the length of the player array, m is the number of cards in a deck, k the is number of cards at intitialisation of a game, l is the length of the array attribute for the list data structure and p is the length attribute of the sorted list data structure; a breakdown of why this is the case can be seen below
        """
        NumPlayers = 0 #O(1) - assignment
        for i in range(players.__len__()): #O(n) n = length of the player array, iterates through the length of the player arrays length
            self.players.append(players[i]) #O(1) - only comparison, mathmatical and assignment operations
            NumPlayers += 1 #O(1) - addition operation

        GameCards = self.generate_cards() #O(m) m = the number of cards in a deck
        cardIndex = 0 #O(1) - assignment
        
        for _ in range(Constants.NUM_CARDS_AT_INIT): #O(k) k = number of cards at intitialisation of a game, iterates through the length of the number of cards
            for _ in range(NumPlayers): #O(n) n = length of the player array (held by variable for convinience sake), iterates through the length of the player arrays length
                playerhand = self.players.serve() #O(1) - only comparison, mathmatical and assignment operations
                playerhand.add_card(GameCards[cardIndex]) #O(1) or O(l + p) where l is the length of the array attribute for the list data structure and p is the length attribute of the sorted list data structure (dependent on where card being added into hand) - all due to the add_card function (see that page for breakdown of complexity of that function, redundent to repeat)
                self.players.append(playerhand) #O(1) - only comparison, mathmatical and assignment operations
                cardIndex += 1 #O(1) - assignment

        while cardIndex < GameCards.__len__(): #O(1) - comparison and a return statment (within __len__() function)
            self.draw_pile.push(GameCards.__getitem__(cardIndex)) #O(1) - both functions only use comparison, mathmatical and return operations
            cardIndex += 1 #O(1) - assignment

        FirstCard = self.draw_pile.pop() #O(1) - the function only uses comparison, mathmatical and return operations
        self.discard_pile.append(FirstCard) #O(1) - the function only uses comparison, mathmatical and return operations

        while FirstCard.label in {CardLabel.SKIP, CardLabel.REVERSE, CardLabel.DRAW_TWO, CardLabel.CRAZY, CardLabel.DRAW_FOUR}: #O(1) - performing a comparison only
            FirstCard = self.draw_pile.pop() #O(1) - the function only uses comparison, mathmatical and return operations
            self.discard_pile.append(FirstCard) #O(1) - the function only uses comparison, mathmatical and return operations

        self.current_color = FirstCard.color #O(1) - assignment
        self.current_label = FirstCard.label #O(1) - assignment

    def crazy_play(self, card: Card) -> None:
        """
        Method to play a crazy card

        Args:
            card (Card): The card to be played

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) the best and worst case complexities of this function is wholly reliant on the best and worst case complexities of the draw card function as every other action within the function has a complexity of constant, meaning the best and worst case complexities of this function should mirror that of the draw_card function, which for the best case is constant for the reasons stated in the draw_card documentation.
            Worst Case Complexity: O(n + m) (where n is the length of the array attribute for the list data structure and m is the length attribute of the sorted list data structure), as stated above, the complexities of this function mimic that of the draw_card function as such the worst case complexity of this function is O(n + m) (defined at start), for the reasons stated in the draw_card documentation.
        """
        randomcolor = CardColor(RandomGen.randint(0,3)) #O(1)
        self.current_color = randomcolor #O(1)
        if card.label == CardLabel.DRAW_FOUR: #O(1)
            for _ in range(4): #O(1)
                self.draw_card(self.next_player(),False) #Next player = O(1), draw_card = O(1) best case, O(n + m) (n is the length of the array attribute for the list data structure and m is the length attribute of the sorted list data structure) worst case

    def play_reverse(self) -> None:
        """
        Method to play a reverse card

        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n) where n is the length of the player queue attribute, this function uses the serve, append, push and pop functions, however all of these are constant functions. Additionally however it iterates through the length of the player queue twice to use the aforementioned functions, meaning the overall complexity will be O(length of the queue) in the best and worst case since it will do the exact same steps no matter how many times it is ran.
            Worst Case Complexity: O(n) where n is the length of the player queue attribute, as stated above this function has the same best and worst case complexity as it runs the same steps every single time.
        """
        reversestack = ArrayStack(Constants.MAX_PLAYERS) #O(1)
        for _ in range(self.players.__len__()): #O(n) - n = length of player queue attribute
            reversestack.push(self.players.serve()) #O(1)
        for _ in range(reversestack.__len__()): #O(n) - n = length of player queue attribute
            self.players.append(reversestack.pop()) #O(1)

    def play_skip(self) -> None:
        """
        Method to play a skip card

        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) this function runs both the serve and append functions for the queue and both functions are constant complexities as every action in both is either an assignment, calculation or comparison, which are all constant actions, making the overall complexity in the best case constant.
            Worst Case Complexity: O(1) this function will run the exact same in the worst case as it would the best case, hence for the same justification, the worst case time complexity is also constant.
        """
        tempholder = self.players.serve() #O(1)
        self.players.append(tempholder) #O(1) 

    def draw_card(self, player: Player, playing: bool) -> Card | None:
        """
        Method to draw a card from the deck

        Args:
            player (Player): The player who is drawing the card
            playing (bool): A boolean indicating if the player is able to play the card

        Returns:
            Card - When drawing a playable card, other return None

        Complexity:
            Best Case Complexity: O(1) the bestcase scnario would occur when a person is able to play when drawing a card and draws a card that they can place down, because the only functions that would get run within this function would be pop, which is constant, followed by a return and a few comparisons which are also constant, making the best case time complexity for this function to be constant overall.
            Worst Case Complexity: O(n + m) (where n is the length of the array attribute for the list data structure and m is the length attribute of the sorted list data structure), the worst case scenario would occur when the player draws a card and is unable to play it meaning it will have to be added to their hand, calling the add function. Again in the worst case this would also occur when the list data structure storing the cards is already full, requring the resize function to be called which has a time complexity of O(n + m) where n is the length of the array attribute for the list data structure and m is the length attribute of the sorted list data structure as for n, it creates a refferential array, which as stated in previously, when initalised has a time complexity of O(length of array) in best and worst case scenarios. Additionally a for loop is run which iterates for the length of the length attribute of the data structure, making the resize function O(n + m) for worst case. Additionally the binary search that also runs in the _index_to_add function is also run, but it's worst case complexity would be O(logk) where k is the length of the list data structure, but since the complexity of the resize function trumps this, the overall time complexity for this function in the worst case scenario is O(n + m) (defined at start).
        """
        drawedcard = self.draw_pile.pop() #O(1)
        if playing == True: #O(1)
            if drawedcard.color == self.current_color or drawedcard.color == {CardColor.CRAZY}: #O(1)
                return drawedcard #O(1)
        else:
            player.add_card(drawedcard) #O(n + m) (n is the length of the array attribute for the list data structure and m is the length attribute of the sorted list data structure) or #O(1) depending on the card being added
            return None #O(1)

    def next_player(self) -> Player:
        """
        Method to get the next player

        Args:
            None

        Returns:
            Player: The next player

        Complexity:
            Best Case Complexity: O(1), This function will always call the peek function which merely checks if the queue is full, which has comnstant complexity, then uses a series of assigments to return the item at the start of the queue, meaning it will run the same for the same amount of time, every time regardless of best or worst case, making the best case time complexity constant.
            Worst Case Complexity: O(1), As stated above this function will run the same amount regardless of best or worst case making its worst case complexity also constant for the same reasoning.
        """
        
        nextplayer = self.players.peek() #O(1)
        return nextplayer #O(1)

    def play_game(self) -> Player:
        """
        Method to play the game

        Args:
            None

        Returns:
            Player: The winner of the game

        Complexity:
            Best Case Complexity: N/A (stated in brief that this is not needed)
            Worst Case Complexity: N/A (stated in brief that this is not needed)
        """
        while True:
            self.current_player = self.players.serve()
            canplaycard = False

            for i in range(self.current_player.__len__()):
                cardholder = self.current_player.__getitem__(i)
                if cardholder.color == self.current_color or cardholder.label == self.current_label or cardholder.color == CardColor.CRAZY:
                    playablecard = self.current_player.play_card(i)
                    self.discard_pile.append(playablecard)
                    self.current_color = playablecard.color
                    self.current_label = playablecard.label
                    canplaycard = True
                    break
            
            if canplaycard == True:
                if playablecard.label == CardLabel.REVERSE:
                    self.play_reverse()
                if playablecard.label == CardLabel.SKIP:
                    self.play_skip()
                if playablecard.label == CardLabel.DRAW_TWO:
                    for _ in range(2):
                        self.draw_card(self.next_player(),False)
                    self.play_skip()
                if playablecard.label == CardLabel.CRAZY:
                    self.crazy_play(playablecard)
                if playablecard.label == CardLabel.DRAW_FOUR:
                    self.crazy_play(playablecard)
                    self.play_skip()
            
            if canplaycard == False:
                drawncard = self.draw_card(self.current_player,True)
                if drawncard is None:
                    pass
                else:
                    self.current_color = drawncard.color
                    self.current_label = drawncard.label

                    if drawncard.label == CardLabel.REVERSE:
                        self.play_reverse()
                    elif drawncard.label == CardLabel.SKIP:
                        self.play_skip()
                    elif drawncard.label == CardLabel.DRAW_TWO:
                        for _ in range(2):
                            self.draw_card(self.next_player(),False)
                        self.play_skip()
                    elif drawncard.label == CardLabel.CRAZY:
                        self.crazy_play(drawncard)
                    elif drawncard.label == CardLabel.DRAW_FOUR:
                        self.crazy_play(drawncard)
                        self.play_skip()
            
            if self.draw_pile.is_empty() == True:
                topcard = self.discard_pile.serve()
                temp_array = ArraySortedList(self.discard_pile.__len__())

                for i in range(self.discard_pile.__len__()):
                    temp_array.add(self.discard_pile.serve())
                
                random_temp_array = RandomGen.random_shuffle(temp_array)

                for i in range(random_temp_array):
                    self.draw_pile.push(random_temp_array.__getitem__(i))

                self.discard_pile.append(topcard)

                while topcard.label in {CardLabel.SKIP, CardLabel.REVERSE, CardLabel.DRAW_TWO, CardLabel.CRAZY, CardLabel.DRAW_FOUR}:
                    topcard = self.draw_pile.pop()
                    self.discard_pile.append(topcard)

                self.current_color = topcard.color
                self.current_label = topcard.label

            if self.current_player.__len__() == 0:
                return self.current_player
            
            self.players.append(self.current_player)
            
        


def test_case():
    players: ArrayR[Player] = ArrayR(4)
    players[0] = Player("Alice", 0)
    players[1] = Player("Bob", 1)
    players[2] = Player("Charlie", 2)
    players[3] = Player("David", 3)
    g: Game = Game()
    g.initialise_game(players)
    winner: Player = g.play_game()
    print(f"Winner is {winner.name}")


if __name__ == '__main__':
    test_case()
