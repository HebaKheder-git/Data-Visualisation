from random import randint

class Die:
    """a class that dreates x-sided die"""

    def __init__(self , num_sides=6):
        """intializes the die with number of sides"""

        self.num_sides = num_sides

    def roll(self):
        """rolls the die and returns the number shown"""

        return randint(1 , self.num_sides) 