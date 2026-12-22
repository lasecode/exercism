"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""



EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """

    bake_time_remaining = EXPECTED_BAKE_TIME - elapsed_bake_time
    return bake_time_remaining




def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time in minutes.

    Parameters:
        number_of_layers (int): The number of layers added.

    Returns:
        int: The Preparation time (in minutes) derived from 'Preparation_TIME'.

    Function that takes the number_of_layers you want to add to the lasagna as an argument and returns
    how many minutes you would spend making them.
    """
    
    preparation_time_in_minutes = number_of_layers * PREPARATION_TIME
    return preparation_time_in_minutes
    




def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed time in minutes.

    Parameters:
        number_of_layers (int): The number of layers added to the lasagna.
        elapsed_bake_time(int): The number of minutes the lasagna has spent baking in the oven already

    Returns:
        int: The total minutes you have been in the kitchen cooking.

    Function should return the total minutes you have been in the kitchen cooking — your preparation
    time layering + the time the lasagna has spent baking in the oven.
    """
    elapsed_time_in_minutes = ( number_of_layers * PREPARATION_TIME ) + elapsed_bake_time
    return elapsed_time_in_minutes
    



# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)

