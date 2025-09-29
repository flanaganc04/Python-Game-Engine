# engine/input.py
import pygame

class InputHandler:
    """
    A class to handle user input from the keyboard using Pygame.

    Attributes
    ----------
    keys : dict
        A dictionary storing the current state of all keyboard keys.

    Methods
    -------
    update()
        Updates the state of all keys.
    is_key_pressed(key)
        Checks if a specific key is currently pressed.
    """

    def __init__(self):
        """
        Initializes the InputHandler and sets up the key state dictionary.

        Example
        -------
        >>> input_handler = InputHandler()
        """
        self.keys = {}

    def update(self):
        """
        Updates the state of all keys by querying Pygame's key state.

        Example
        -------
        >>> input_handler = InputHandler()
        >>> # Call this method once per frame to update key states
        >>> input_handler.update()
        """
        self.keys = pygame.key.get_pressed()

    def is_key_pressed(self, key):
        """
        Checks if a specific key is currently pressed.

        Parameters
        ----------
        key : int
            The key code of the key to check (e.g., pygame.K_LEFT for the left arrow key).

        Returnsa
        -------
        bool
            True if the key is pressed, False otherwise.

        Example
        -------
        >>> input_handler = InputHandler()
        >>> input_handler.update()  # Make sure to call update() first
        >>> if input_handler.is_key_pressed(pygame.K_SPACE):
        >>>     print("Space key is pressed")
        """
        return self.keys[key]
