# engine/audio.py
import pygame

class AudioManager:
    """
    A class to manage and play audio in a game using Pygame.

    Attributes
    ----------
    None

    Methods
    -------
    play_sound(sound_file)
        Plays a sound effect from the specified file.
    """

    def __init__(self):
        """
        Initializes the AudioManager by setting up the Pygame mixer.
        """
        pygame.mixer.init()

    def play_sound(self, sound_file):
        """
        Plays a sound effect from the specified file.

        Parameters
        ----------
        sound_file : str
            The path to the sound file (e.g., 'assets/sounds/jump.wav').

        Example
        -------
        >>> audio_manager = AudioManager()
        >>> audio_manager.play_sound('assets/sounds/jump.wav')
        """
        sound = pygame.mixer.Sound(sound_file)
        sound.play()
