import pygame
import math

pygame.init()

# ----------------
# Окно
# ----------------
WIDTH, HEIGHT = 700, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man Mobile")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# ----------------
# Цвета
# ----------------
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GRAY = (80, 80, 80)

# ----------------
# Карта
# ----------------
CELL = 35

maze = [
    "####################",
    "#........##........#",
    "#.####.#.##.#.####.#",
    "#..................#",
    "#.####.######.####.#",
    "#..................#",
    "#.####.#.##.#.####.#",
    "#........P.........#",
    "####################"
]

# Игрок
player_x = 0
player_y = 0

dots = []

for y, row in enumerate(maze):
    for x, cell in enumerate(row):

        if cell == "P":
            player_x = x * CELL + CELL // 2
            player_y = y * CELL + CELL // 2

        if cell == ".":
            dots.append([
                x * CELL + CELL // 2,
                y * CELL + CELL // 2
            ])

# Призрак
ghost_x = 350
ghost_y = 140

# Движение
dx = 0
dy = 0
speed = 4

score = 0
running = True

# ----------------
# Кнопки управления
# ----------------
up_btn = pygame.Rect(300, 620, 100, 60)
left_btn = pygame.Rect(190, 690, 100, 60)
right_btn = pygame.Rect(410, 690, 100, 60)
down_btn = pygame.Rect(300, 760, 100, 60)

# ----------------
# Проверка стены
# ----------------
def wall(px, py):

    grid_x = px // CELL
    grid_y = py // CELL

    if grid_y < 0 or grid_y >= len(maze):
        return True

    if grid_x < 0 or grid_x >= len(maze[0]):
        return True

    return maze[grid_y][grid_x] == "#"

# ----------------
# Игра
# ----------------
while running:

    clock.tick(60)

    # События
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Нажатие на экран
        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_pos = event.pos

            if up_btn.collidepoint(mouse_pos):
                dx = 0
                dy = -speed

            if down_btn.collidepoint(mouse_pos):
                dx = 0
                dy = speed

            if left_btn.collidepoint(mouse_pos):
                dx = -speed
                dy = 0

            if right_btn.collidepoint(mouse_pos):
                dx = speed
                dy = 0

    # Движение игрока
    new_x = player_x + dx
    new_y = player_y + dy

    if not wall(new_x, new_y):
        player_x = new_x
        player_y = new_y

    # Движение призрака
    if ghost_x < player_x:
        ghost_x += 2
    if ghost_x > player_x:
        ghost_x -= 2

    if ghost_y < player_y:
        ghost_y += 2
    if ghost_y > player_y:
        ghost_y -= 2

    # Съедание точек
    for dot in dots[:]:

        distance = math.hypot(player_x - dot[0], player_y - dot[1])

        if distance < 15:
            dots.remove(dot)
            score += 1

    # Проигрыш
    if math.hypot(player_x - ghost_x, player_y - ghost_y) < 20:

        screen.fill(BLACK)

        lose = font.render("GAME OVER", True, RED)
        screen.blit(lose, (250, 350))

        pygame.display.update()
        pygame.time.delay(3000)

        running = False

    # Победа
    if len(dots) == 0:

        screen.fill(BLACK)

        win = font.render("YOU WIN!", True, YELLOW)
        screen.blit(win, (260, 350))

        pygame.display.update()
        pygame.time.delay(3000)

        running = False

    # ----------------
    # Рисование
    # ----------------
    screen.fill(BLACK)

    # Стены
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):

            if cell == "#":
                pygame.draw.rect(
                    screen,
                    BLUE,
                    (x * CELL, y * CELL, CELL, CELL)
                )

    # Точки
    for dot in dots:
        pygame.draw.circle(screen, WHITE, dot, 5)

    # Pac-Man
    pygame.draw.circle(screen, YELLOW, (player_x, player_y), 15)

    # Глаз
    pygame.draw.circle(screen, BLACK, (player_x + 5, player_y - 5), 3)

    # Призрак
    pygame.draw.circle(screen, RED, (ghost_x, ghost_y), 15)

    # Счёт
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    # ----------------
    # Кнопки
    # ----------------
    pygame.draw.rect(screen, GRAY, up_btn, border_radius=15)
    pygame.draw.rect(screen, GRAY, down_btn, border_radius=15)
    pygame.draw.rect(screen, GRAY, left_btn, border_radius=15)
    pygame.draw.rect(screen, GRAY, right_btn, border_radius=15)

    screen.blit(font.render("UP", True, WHITE), (325, 635))
    screen.blit(font.render("DOWN", True, WHITE), (310, 775))
    screen.blit(font.render("LEFT", True, WHITE), (215, 705))
    screen.blit(font.render("RIGHT", True, WHITE), (425, 705))

    pygame.display.update()

pygame.quit()