import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 400, 600
BIRD_WIDTH, BIRD_HEIGHT = 34, 24
PIPE_WIDTH, PIPE_HEIGHT = 52, 320
GAP = 150
GRAVITY = 0.5
JUMP_STRENGTH = -8
PIPE_SPEED = 3
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)

# Set up display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)

class Bird:
    def __init__(self):
        self.x = 50
        self.y = HEIGHT // 2
        self.vel = 0
        self.rect = pygame.Rect(self.x, self.y, BIRD_WIDTH, BIRD_HEIGHT)

    def update(self):
        self.vel += GRAVITY
        self.y += self.vel
        self.rect.y = int(self.y)

    def jump(self):
        self.vel = JUMP_STRENGTH

    def draw(self, surface):
        pygame.draw.rect(surface, BLACK, self.rect)

class Pipe:
    def __init__(self, x):
        self.x = x
        self.height = random.randint(50, HEIGHT - GAP - 50)
        self.top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.height)
        self.bottom_rect = pygame.Rect(self.x, self.height + GAP, PIPE_WIDTH, HEIGHT - self.height - GAP)

    def update(self):
        self.x -= PIPE_SPEED
        self.top_rect.x = self.x
        self.bottom_rect.x = self.x

    def draw(self, surface):
        pygame.draw.rect(surface, GREEN, self.top_rect)
        pygame.draw.rect(surface, GREEN, self.bottom_rect)

    def off_screen(self):
        return self.x + PIPE_WIDTH < 0

    def collide(self, bird):
        return self.top_rect.colliderect(bird.rect) or self.bottom_rect.colliderect(bird.rect)

def draw_text(text, surface, x, y):
    img = font.render(text, True, BLACK)
    surface.blit(img, (x, y))

def main():
    bird = Bird()
    # Initialize multiple pipes at different positions
    pipes = [Pipe(WIDTH + 100 + i * 200) for i in range(3)]
    score = 0
    running = True
    game_over = False

    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not game_over:
                    bird.jump()
                if event.key == pygame.K_r and game_over:
                    main()
                    return

        if not game_over:
            bird.update()
            # Spawn a new pipe when the rightmost pipe is far enough left
            if pipes[-1].x < WIDTH - 200:
                pipes.append(Pipe(WIDTH))
            for pipe in pipes:
                pipe.update()
                if pipe.collide(bird):
                    game_over = True
                if pipe.x + PIPE_WIDTH < bird.x and not hasattr(pipe, 'scored'):
                    score += 1
                    pipe.scored = True
            pipes = [pipe for pipe in pipes if not pipe.off_screen()]
            if bird.y > HEIGHT - BIRD_HEIGHT or bird.y < 0:
                game_over = True

        # Draw
        screen.fill(WHITE)
        bird.draw(screen)
        for pipe in pipes:
            pipe.draw(screen)
        draw_text(f"Score: {score}", screen, 10, 10)
        if game_over:
            draw_text("Game Over!", screen, WIDTH // 2 - 100, HEIGHT // 2 - 50)
            draw_text("Press R to Restart", screen, WIDTH // 2 - 130, HEIGHT // 2)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
