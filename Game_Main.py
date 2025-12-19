import pygame
import random

pygame.init()

# Set up the screen
screen_width = 1100
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Zombie Attack")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


# Create the playable character
class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("Assets/survivor-model.png").convert_alpha()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 5
        # tighten the hitbox
        self.hitbox = pygame.Rect(10, 10, 40, 40)

    def update(self, keys):
        # Player movement
        if keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_s]:
            self.rect.y += self.speed
        # Update hitbox position
        self.hitbox.center = self.rect.center

# Creates class for the zombie

class Zombie(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("Assets/Zombie-model.png").convert_alpha()
        self.rect = self.image.get_rect(center=(x, y))
        # Define custom hitbox for zombie
        self.hitbox = pygame.Rect(10, 10, 40, 40)
        self.speed = 3  # Initial speed

    def update(self, player):
        # Move zombie towards the player
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        dist = max(1, abs(dx) + abs(dy))
        self.rect.x += dx / dist * self.speed
        self.rect.y += dy / dist * self.speed
        # Update hitbox position
        self.hitbox.center = self.rect.center

# Create groups
all_sprites = pygame.sprite.Group()
zombies = pygame.sprite.Group()

# initialize the player
player = Player(100, 100)
all_sprites.add(player)

# Score variables
score = 0
font = pygame.font.Font(None, 36)
game_over_font = pygame.font.Font(None, 72)

# Main game loop
clock = pygame.time.Clock()
running = True
game_over = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:

        keys = pygame.key.get_pressed()
        player.update(keys)

        # Spawns a new zombie for every 500 score
        if score % 500 == 0:
            zombie = Zombie(random.randint(0, screen_width), random.randint(0, screen_height))
            all_sprites.add(zombie)
            zombies.add(zombie)

        for zombie in zombies:
            zombie.update(player)

        # If the zombie touches player the game ends
        for zombie in zombies:
            if player.hitbox.colliderect(zombie.hitbox):
                game_over = True

        # Increase score over time
        score += 1

        # Increase zombie speed every 600 score to prevent bunching and increase difficulty
        if score % 600 == 0:
            for zombie in zombies:
                zombie.speed += 0.40

    screen.fill(WHITE)
    all_sprites.draw(screen)

    # Display final score
    if game_over:
        game_over_text = game_over_font.render("Game Over", True, BLACK)
        final_score_text = font.render(f"Final Score: {score}", True, BLACK)
        screen.blit(game_over_text, (screen_width // 2 - game_over_text.get_width() // 2, screen_height // 2 - 50))
        screen.blit(final_score_text, (screen_width // 2 - final_score_text.get_width() // 2, screen_height // 2 + 50))
    else:
        # Displays score at top left of screen
        score_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()