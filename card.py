from enum import auto, IntEnum


class CardColor(IntEnum):
    """
    Enum class for the color of the card
    """
    RED = 0
    BLUE = auto()
    GREEN = auto()
    YELLOW = auto()
    CRAZY = auto()


class CardLabel(IntEnum):
    """
    Enum class for the value of the card
    """
    ZERO = 0
    ONE = auto()
    TWO = auto()
    THREE = auto()
    FOUR = auto()
    FIVE = auto()
    SIX = auto()
    SEVEN = auto()
    EIGHT = auto()
    NINE = auto()
    SKIP = auto()
    REVERSE = auto()
    DRAW_TWO = auto()
    CRAZY = auto()
    DRAW_FOUR = auto()


class Card:
    def __init__(self, color: CardColor, label: CardLabel) -> None:
        """
        Constructor for the Card class

        Args:
            color (CardColor): The color of the card
            label (CardLabel): The label of the card

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) because there are only 2 lines that only assign values to the attributes and assignment is only a constant complexity.
            Worst Case Complexity: O(1) because because there are only 2 lines that only assign values to the attributes and assignment is only a constant complexity, meaning there would be no change when compared to best case.
        """
        self.color = color #O(1)
        self.label = label #O(1)
    
    def __lt__(self, Card2: 'Card') -> bool:
        """
        Magic method to handle when 2 card objects are compared using the "<" operator

        Args:
            Card2 (Card): the Card object that is being compared with the Card object using this function

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) because all lines of code in this function are performing comparisons between 2 values, and doing so is a constant complexity as it will always happen the same number of times, no matter how many times it is run, making the time complexity constant.
            Worst Case Complexity: O(1) because as stated above, the same thing will happen no matter how many times the code is run, making this function have a constant time complexity for both its best and worst case.
        """
        if self.color == Card2.color: #O(1)
            return self.label < Card2.label #O(1)
        return self.color < Card2.color #O(1)

    def __le__(self, Card2: 'Card') -> bool:
        """
        Magic method to handle when 2 card objects are compared using the "<=" operator

        Args:
            Card2 (Card): the Card object that is being compared with the Card object using this function

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) because all lines of code in this function are performing comparisons between 2 values, and doing so is a constant complexity as it will always happen the same number of times, no matter how many times it is run, making the time complexity constant.
            Worst Case Complexity: O(1) because as stated above, the same thing will happen no matter how many times the code is run, making this function have a constant time complexity for both its best and worst case.
        """
        return self < Card2 or self == Card2 #O(1)

    def __eq__(self, Card2: 'Card') -> bool:  
        """
        Magic method to handle when 2 card objects are compared using the "=" operator

        Args:
            Card2 (Card): the Card object that is being compared with the Card object using this function

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) because all lines of code in this function are performing comparisons between 2 values, and doing so is a constant complexity as it will always happen the same number of times, no matter how many times it is run, making the time complexity constant.
            Worst Case Complexity: O(1) because as stated above, the same thing will happen no matter how many times the code is run, making this function have a constant time complexity for both its best and worst case.
        """
        return self.color == Card2.color and self.label == Card2.label #O(1)

    def __str__(self) -> str:
        """
        Returns a string representation of of the Card object for troubleshooting

        Args:
            None

        Returns:
            str: String representation of the Card object

        Complexity:
            Best Case Complexity: O(1) because the function merely returns the attributes for the objects, AKA, it is calling the attributes to return as a string which is just 2 constant calls, making the overall complexity constant.
            Worst Case Complexity: O(1) because anytime this function is run, the exact same thing will happen, meaning their is no difference to the complexity between best and worst case.
        """
        return f'{self.color},{self.label}' #O(1)
