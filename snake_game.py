
import pygame
import random

pygame.init()

WIDTH = 600
HEIGHT = 400
BLOCK = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

snake = [(100, 100), (80, 100), (60, 100)]
direction = (BLOCK, 0)

food = (
    random.randrange(0, WIDTH, BLOCK),
    random.randrange(0, HEIGHT, BLOCK)
)

score = 0
running = True
game_over = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, BLOCK):
                direction = (0, -BLOCK)
            elif event.key == pygame.K_DOWN and direction != (0, -BLOCK):
                direction = (0, BLOCK)
            elif event.key == pygame.K_LEFT and direction != (BLOCK, 0):
                direction = (-BLOCK, 0)
            elif event.key == pygame.K_RIGHT and direction != (-BLOCK, 0):
                direction = (BLOCK, 0)

    if not game_over:
        new_head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        eating = new_head == food
        body = snake if eating else snake[:-1]

        if (new_head[0] < 0 or new_head[0] >= WIDTH or
            new_head[1] < 0 or new_head[1] >= HEIGHT or
            new_head in body):
            game_over = True
        else:
            snake.insert(0, new_head)

            if eating:
                score += 1
                food = (
                    random.randrange(0, WIDTH, BLOCK),
                    random.randrange(0, HEIGHT, BLOCK)
                )
            else:
                snake.pop()

    screen.fill((0, 0, 0))

    for part in snake:
        pygame.draw.rect(screen, (0, 255, 0),
                         (part[0], part[1], BLOCK, BLOCK))

    pygame.draw.rect(screen, (255, 0, 0),
                     (food[0], food[1], BLOCK, BLOCK))

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    if game_over:
        message = font.render("GAME OVER!", True, (255, 255, 0))
        screen.blit(message, (220, 180))

    pygame.display.update()
    clock.tick(10)

pygame.quit()
