import pygame

import pygame
import random

# Define as cores usadas no jogo
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Define as dimensões da tela
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600

# Define a classe PacMan
class PacMan(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([20, 20])
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect()
        self.rect.x = SCREEN_WIDTH // 2
        self.rect.y = SCREEN_HEIGHT // 2

    def update(self):
        # Movimenta o PacMan usando as teclas de seta
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
        elif keys[pygame.K_RIGHT]:
            self.rect.x += 5
        elif keys[pygame.K_UP]:
            self.rect.y -= 5
        elif keys[pygame.K_DOWN]:
            self.rect.y += 5

        # Mantém o PacMan dentro da tela
        if self.rect.x < 0:
            self.rect.x = 0
        elif self.rect.x > SCREEN_WIDTH - self.rect.width:
            self.rect.x = SCREEN_WIDTH - self.rect.width
        if self.rect.y < 0:
            self.rect.y = 0
        elif self.rect.y > SCREEN_HEIGHT - self.rect.height:
            self.rect.y = SCREEN_HEIGHT - self.rect.height

# Define a função principal
def main():
    # Inicializa o pygame
    pygame.init()

    # Cria a tela do jogo
    screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])

    # Define o título da janela
    pygame.display.set_caption('PacMan')

    # Cria o PacMan
    pacman = PacMan()

    # Cria o grupo de sprites
    all_sprites = pygame.sprite.Group()
    all_sprites.add(pacman)

    # Define o relógio do jogo
    clock = pygame.time.Clock()

    # Define a variável que controla o loop do jogo
    done = False

    # Loop principal do jogo
    while not done:
        # Trata eventos do jogo
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        # Atualiza todos os sprites
        all_sprites.update()

        # Desenha a tela do jogo
        screen.fill(BLACK)
        all_sprites.draw(screen)
        pygame.display.flip()

        # Define a taxa de quadros do jogo
        clock.tick(60)

    # Finaliza o pygame
    pygame.quit()

# Chama a função principal
if __name__ == '__main__':
    main()





# Define as cores usadas no jogo
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)

# Define as dimensões da tela
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

# Define as dimensões dos blocos
BLOCK_WIDTH = 20
BLOCK_HEIGHT = 20

# Define a classe PacMan
class PacMan(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([20, 20])
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect()
        self.rect.x = SCREEN_WIDTH // 2
        self.rect.y = SCREEN_HEIGHT // 2

    def update(self):
        # Movimenta o PacMan usando as teclas de seta
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
        elif keys[pygame.K_RIGHT]:
            self.rect.x += 5
        elif keys[pygame.K_UP]:
            self.rect.y -= 5
        elif keys[pygame.K_DOWN]:
            self.rect.y += 5

        # Mantém o PacMan dentro da tela
        if self.rect.x < 0:
            self.rect.x = 0
        elif self.rect.x > SCREEN_WIDTH - self.rect.width:
            self.rect.x = SCREEN_WIDTH - self.rect.width
        if self.rect.y < 0:
            self.rect.y = 0
        elif self.rect.y > SCREEN_HEIGHT - self.rect.height:
            self.rect.y = SCREEN_HEIGHT - self.rect.height

# Define a classe Ghost
class Ghost(pygame.sprite.Sprite):
    def __init__(self, color):
        super().__init__()
        self.image = pygame.Surface([20, 20])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(SCREEN_WIDTH - self.rect.width)
        self.rect.y = random.randrange(SCREEN_HEIGHT - self.rect.height)

    def update(self):
        # Movimenta o fantasma aleatoriamente
        self.rect.x += random.randrange(-5, 6)
        self.rect.y += random.randrange(-5, 6)

        # Mantém o fantasma dentro da tela
        if self.rect.x < 0:
            self.rect.x = 0
        elif self.rect.x > SCREEN_WIDTH - self.rect.width:
            self.rect.x = SCREEN_WIDTH - self.rect.width
        if self.rect.y < 0:
            self.rect.y = 0
        elif self.rect.y > SCREEN_HEIGHT - self.rect.height:
            self.rect.y = SCREEN_HEIGHT - self.rect.height

# Define a função que desenha o labirinto
def draw_maze(screen):
    # Define as dimensões dos blocos de caminho
    PATH_WIDTH = 40
    PATH_HEIGHT = 40

    # Define as dimensões dos blocos de parede
    WALL_WIDTH = 20
    WALL_HEIGHT = 20

    # Define a lista de paredes
    walls = [
        pygame.Rect(0, 0,
