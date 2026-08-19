import pygame, sys, random

pygame.init()
w, h = 600, 400
screen = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

snake = [(100, 50), (90, 50), (80, 50)]
dx, dy = 10, 0
food = (random.randrange(1, w//10)*10, random.randrange(1, h//10)*10)
score = 0

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_UP and dy == 0: dx, dy = 0, -10
            if e.key == pygame.K_DOWN and dy == 0: dx, dy = 0, 10
            if e.key == pygame.K_LEFT and dx == 0: dx, dy = -10, 0
            if e.key == pygame.K_RIGHT and dx == 0: dx, dy = 10, 0

    x, y = snake[0]
    x = (x + dx) % w
    y = (y + dy) % h
    snake.insert(0, (x, y))

    if snake[0] == food:
        score += 1
        food = (random.randrange(1, w//10)*10, random.randrange(1, h//10)*10)
    else:
        snake.pop()

    if len(snake) != len(set(snake)):
        pygame.quit()
        sys.exit()

    screen.fill((0,0,0))
    for s in snake:
        pygame.draw.rect(screen, (0,255,0), (*s,10,10))
    pygame.draw.rect(screen, (255,0,0), (*food,10,10))

    text = font.render("Score: " + str(score), True, (255,255,255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(15)
