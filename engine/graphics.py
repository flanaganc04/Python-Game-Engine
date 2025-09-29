# engine/graphics.py
import pygame

class Renderer:
    """
    Handles rendering of game graphics, including drawing game objects and setting a background.

    Attributes:
        screen (pygame.Surface): The surface representing the window where graphics are drawn.
        clock (pygame.time.Clock): The clock used to control the frame rate.
        background (pygame.Surface or None): The background image to be drawn behind game objects. None if no background is set.

    Example Usage:
        # Initialize the renderer with window dimensions
        renderer = Renderer(800, 600)
        
        # Set a background image
        renderer.set_background('assets/images/background.png')

        # Create a surface to draw
        image = pygame.image.load('assets/images/player.png')

        # Main game loop
        while running:
            # Clear the screen with the background image
            renderer.clear()
            
            # Draw the player image at a specific position
            renderer.draw(image, (100, 100))
            
            # Update the display
            renderer.update()
    """

    def __init__(self, width, height):
        """
        Initializes the Renderer instance with the given screen width and height.

        Args:
            width (int): The width of the window.
            height (int): The height of the window.
        """
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        self.background = None  # Add an attribute for the background image

    def set_background(self, background_image_path):
        """
        Load and set the background image.

        Args:
            background_image_path (str): Path to the background image file.
        
        This method loads the image file and sets it as the background. If the background image is set, it will be drawn
        in the `clear` method.
        """
        self.background = pygame.image.load(background_image_path)
    
    def clear(self, color=(0, 0, 0)):
        """
        Clear the screen with the background image or a solid color.

        Args:
            color (tuple): RGB color to fill the screen with if no background is set. Defaults to black (0, 0, 0).

        This method fills the screen with the background image if available. If no background is set, it will fill the
        screen with the specified color.
        """
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(color)

    def draw(self, surface, position):
        """
        Draw a surface (e.g., a game object) at a specified position on the screen.

        Args:
            surface (pygame.Surface): The surface to be drawn on the screen.
            position (tuple): The (x, y) position where the surface will be drawn.
        
        This method blits the specified surface onto the screen at the given position.
        """
        self.screen.blit(surface, position)

    def update(self):
        """
        Update the display and limit the frame rate to 60 frames per second.

        This method updates the display with any changes made and controls the frame rate to ensure smooth gameplay.
        """
        pygame.display.flip()
        self.clock.tick(60)
