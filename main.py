import pygame
from engine.graphics import Renderer
from engine.input import InputHandler
from engine.physics import Physics
from engine.audio import AudioManager
from engine.game_object import GameObject

def initialize_game():
    pygame.init()
    print("Initializing renderer...")
    renderer = Renderer(800, 600)
    print("Initializing input handler...")
    input_handler = InputHandler()
    print("Initializing physics...")
    physics = Physics()
    print("Initializing audio manager...")
    audio_manager = AudioManager()
    return renderer, input_handler, physics, audio_manager



def load_assets(renderer):
    print("Loading assets...")
    try:
        renderer.set_background('assets/images/background.png')
        print("Background image loaded")
    except FileNotFoundError:
        print("Background image file not found!")
        raise

    try:
        player_image = pygame.image.load('assets/images/New Piskel-1.png')
        print("Player image loaded")
    except FileNotFoundError:
        print("Player image file not found!")
        raise


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))  # Fill screen with black
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()

