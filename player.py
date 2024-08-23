from typing import Any
from card import Card
from constants import Constants
from data_structures.array_sorted_list import ArraySortedList


class Player:
    """
    Player class to store the player details
    """
    def __init__(self, name: str, position: int) -> None:
        """
        Constructor for the Player class

        Args:
            name (str): The name of the player
            position (int): The position of the player

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n) where n is the length of the sorted list being created because when ArraySortedList creates a refferential array, it's initialisations complexity is always O(length of array) in best and worst case (stated in ArrayR documentation) (taking the number of cards at intialisation as a variable not a constant).
            Worst Case Complexity: O(n) where n is the length of the sorted list being created, because of the same justification as above as it is the same for best and worst case.
        """
        self.name = name #O(1)
        self.position = position #O(1)
        self.hand = ArraySortedList(Constants.NUM_CARDS_AT_INIT) #O(n), Refferential Array initialisation

    def add_card(self, card: Card) -> None:
        """
        Method to add a card to the player's hand

        Args:
            card (Card): The card to be added to the player's hand

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1), adding a new card to the would result in the best case scenario when the list storing the cards is not full which skips the resize function which would add extra complexity, the rest of the function consists of assignment and the calling of the _index_to_add function which has a complexity of O(1) (in best case scenario) as there is implementation of a binary search and the best case complexity of binary search is O(1), making the overall time complexity of this function in the best case to be O(1).
            Worst Case Complexity: O(n + m) (where n is the length of the array attribute for the list data structure and m is the length attribute of the sorted list data structure), the worst case scenario would occur when a new card is being added to a list of cards that is already full, requring the resize function to be called which has a time complexity of O(n + m) where n is the length of the array attribute for the list data structure and m is the length attribute of the sorted list data structure as for n, it creates a refferential array, which as stated in the initialisation function, when initalised has a time complexity of O(length of array) in best and worst case scenarios. Additionally a for loop is run which iterates for the length of the length attribute of the data structure, making the resize function O(n + m) for worst case. Additionally the binary search stated above is also run, but it's worst case complexity would be O(logk) where k is the length of the list data structure, but since the complexity of the resize function trumps this, the overall time complexity for this function in the worst case scenario is O(n + m) (defined at start).
        """
        self.hand.add(card) #O(n + m) (n is the length of the array attribute for the list data structure and m is the length attribute of the sorted list data structure) or #O(1) depending on the card being added

    def play_card(self, index: int) -> Card:
        """
        Method to play a card from the player's hand

        Args:
            index (int): The index of the card to be played

        Returns:
            Card: The card at the given index from the player's hand

        Complexity:
            Best Case Complexity: O(1), the best case scenario occurs when the card object being played is at the end of the list because this function would return the card at the end of the list before removing it from the list, meaning the list would need no adjustment, meaning only one constant action's are done making the best case time complexity constant.
            Worst Case Complexity: O(n) where n is the length of the list data structure, the worst case scenario occurs when the card object being played is at the start of the list because this function would return the card at the start of the list before removing it from the list, meaning that the _shuffle_left function would run and iterate through the length of the list to move every item one down to keep the list sorted and formatted properly, making the worst case time complexity O(n).
        """
        item = self.hand.__getitem__(index) #O(1)
        self.hand.delete_at_index(index) #O(n) (n is the length of the list data structure) or o(1) depending on the position of the card being played
        return item #O(1)

    def __len__(self) -> int:
        """
        Method to get the number of cards in the player's hand

        Args:
            None

        Returns:
            int: The number of cards in the player's hand

        Complexity:
            Best Case Complexity: O(1) because this function will only check the attribute for the length of the List Data Strucutre storing the cards in the players hand, and since your only going to be checking the one attribute every time this function is called, the complexity in best and worst case would be constant.
            Worst Case Complexity: O(1) because as stated above the complexity of this function does not change between best and worst case.
        """
        item = self.hand.__len__() #O(1)
        return item #O(1)

    def __getitem__(self, index: int) -> Card:
        """
        Method to get the card at the given index from the player's hand

        Args:
            index (int): The index of the card to be fetched

        Returns:
            Card: The card at the given index from the player's hand

        Complexity:
            Best Case Complexity: O(1) because this function will only check the sorted list at the express index handed to the function, meaning this function will only access the list once every time it is called, making this complexity constant in best and worst case.
            Worst Case Complexity: O(1) because as stated above, this functions complexity is constant for best and worst case.
        """
        item = self.hand.__getitem__(index) #O(1)
        return item #O(1)

    def __str__(self) -> str:
        """
        Returns a string representation of of the Card object for troubleshooting

        Args:
            None

        Returns:
            str: String representation of the Player object

        Complexity:
            Best Case Complexity: O(1) because the function merely returns the attributes for the objects, AKA, it is calling the attributes to return as a string which is just 3 constant calls, making the overall complexity constant.
            Worst Case Complexity: O(1) because anytime this function is run, the exact same thing will happen, meaning their is no difference to the complexity between best and worst case.
        """
        return f'Name: {self.name}, Position: {self.name}, Hand: {self.hand}' #O(1)
