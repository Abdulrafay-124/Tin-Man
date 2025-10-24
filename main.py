import pygame , sys


class Game:
    def __init__(self):

        pygame.init()

        WINDOW_WIDTH = 800
        WINDOW_HEIGHT = 600
        self.clock = pygame.time.Clock()
        self.window = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
        self.img = pygame.image.load("Assets/Background.jpg").convert_alpha()
        self.player_img = pygame.image.load("Assets/Player/idle.png").convert_alpha()
        self.player_img = pygame.transform.scale(self.player_img,size=(50,50))
        pygame.display.set_caption("Tin Man")

    def run(self):

        running = True

        while running:

            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    pygame.quit()
                    sys.exit()
            


            self.window.fill((0,0,0))
            self.window.blit(self.img,(0,0))
            self.window.blit(self.player_img,(100,200))

            
            pygame.display.update()

Game().run()