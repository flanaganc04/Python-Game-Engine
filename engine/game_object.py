import pygame


class GameObject:
    """
    Represents a game object that can be rendered, moved, and interacted with in the game.

    Attributes:
        original_image (pygame.Surface): The original image of the game object.
        image (pygame.Surface): The current image of the game object, which may be flipped.
        rect (pygame.Rect): The rectangle representing the position and size of the game object.
        velocity_y (float): The vertical velocity of the game object.
        on_ground (bool): Whether the game object is on the ground.
        is_jumping (bool): Whether the game object is currently jumping.
        jump_strength (float): The strength of the jump.
        gravity (float): The gravity applied to the game object.
        facing_left (bool): Whether the game object is facing left.
        window_height (int): The height of the game window for boundary checking.
    """

    JUMP_STRENGTH = -10
    GRAVITY = 0.5
    MOVE_SPEED = 5

    def __init__(self, image_path, x, y, window_height):
        """
        Initializes a GameObject instance.

        Args:
            image_path (str): Path to the image file for the game object.
            x (int): Initial x position of the game object.
            y (int): Initial y position of the game object.
            window_height (int): Height of the game window for boundary checking.
        """
        self.original_image = pygame.image.load(image_path)
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(topleft=(x, y))
        self.velocity_y = 0
        self.on_ground = False
        self.is_jumping = False
        self.jump_strength = self.JUMP_STRENGTH
        self.gravity = self.GRAVITY
        self.facing_left = False
        self.window_height = window_height

    def update(self, input_handler, physics):
        """
        Updates the game object's state based on input and physics.

        Args:
            input_handler (InputHandler): The input handler to check for user input.
            physics (Physics): The physics engine to apply gravity and other forces.
        """
        self.handle_movement(input_handler)
        self.handle_jumping(input_handler)
        physics.apply_gravity(self)
        self.check_ground()

    def handle_movement(self, input_handler):
        """
        Handles the movement of the game object based on user input.
        """
        if input_handler.is_key_pressed(pygame.K_a):
            self.rect.x -= self.MOVE_SPEED
            self.facing_left = True
        elif input_handler.is_key_pressed(pygame.K_d):
            self.rect.x += self.MOVE_SPEED
            self.facing_left = False

    def handle_jumping(self, input_handler):
        """
        Handles the jumping of the game object based on user input.
        """
        if input_handler.is_key_pressed(pygame.K_SPACE) and self.on_ground:
            self.velocity_y = self.jump_strength
            self.on_ground = False
            self.is_jumping = True

    def check_ground(self):
        """
        Checks if the game object is on the ground and updates its state.
        """
        if self.rect.bottom >= self.window_height:
            self.rect.bottom = self.window_height
            self.velocity_y = 0
            self.on_ground = True
        else:
            self.on_ground = False

    def draw(self, renderer):
        """
        Draws the game object on the screen with the renderer.

        Args:
            renderer (Renderer): The renderer to use for drawing the game object.
        """
        flipped_image = pygame.transform.flip(self.original_image, self.facing_left, False)
        renderer.draw(flipped_image, self.rect.topleft)
