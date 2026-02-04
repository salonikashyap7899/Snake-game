import pygame
import random
import sys

# ---------------- INIT ----------------
pygame.init()
pygame.mixer.init()

# ---------------- SETTINGS ----------------
WIDTH, HEIGHT = 800, 600
CELL = 20
START_SPEED = 10
MAX_SPEED = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# ---------------- FONTS ----------------
font = pygame.font.SysFont("arial", 28)
big_font = pygame.font.SysFont("arial", 56)

# ---------------- LOAD IMAGES ----------------
grass = pygame.image.load("assets/grass.png").convert()
grass = pygame.transform.scale(grass, (WIDTH, HEIGHT))

food_img = pygame.image.load("assets/food.png").convert_alpha()
food_img = pygame.transform.scale(food_img, (CELL, CELL))

# ---------------- LOAD SOUNDS ----------------
eat_sound = pygame.mixer.Sound("sounds/eat.wav")
gameover_sound = pygame.mixer.Sound("sounds/gameover.wav")

pygame.mixer.music.load("sounds/bg.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

# ---------------- FUNCTIONS ----------------
def draw_background():
    screen.blit(grass, (0, 0))

def draw_snake():
    for i, block in enumerate(snake):
        if i == 0:
            pygame.draw.rect(screen, GREEN, (*block, CELL, CELL))
        else:
            pygame.draw.rect(screen, DARK_GREEN, (*block, CELL, CELL))

def draw_score():
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

def random_food():
    while True:
        x = random.randrange(0, WIDTH, CELL)
        y = random.randrange(0, HEIGHT, CELL)
        if [x, y] not in snake:
            return [x, y]

def move_snake():
    global score, speed, food_pos

    head_x, head_y = snake[0]

    if direction == "UP":
        new_head = [head_x, head_y - CELL]
    elif direction == "DOWN":
        new_head = [head_x, head_y + CELL]
    elif direction == "LEFT":
        new_head = [head_x - CELL, head_y]
    else:
        new_head = [head_x + CELL, head_y]

    snake.insert(0, new_head)

    # Eat food
    if new_head == food_pos:
        score += 1
        eat_sound.play()
        food_pos = random_food()

        # Smooth speed increase
        if speed < MAX_SPEED:
            speed += 0.5
    else:
        snake.pop()

def check_collision():
    head = snake[0]

    # Wall collision
    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        return True

    # Self collision
    if head in snake[1:]:
        return True

    return False

def game_over():
    global score

    final_score = score

    pygame.mixer.music.stop()
    gameover_sound.play()

    waiting = True
    while waiting:
        screen.fill(BLACK)

        over_text = big_font.render("GAME OVER", True, RED)
        score_text = font.render(f"Final Score: {final_score}", True, WHITE)
        info_text = font.render("Press R to Restart | Q to Quit", True, WHITE)

        screen.blit(over_text, (WIDTH // 2 - 160, HEIGHT // 2 - 100))
        screen.blit(score_text, (WIDTH // 2 - 110, HEIGHT // 2 - 30))
        screen.blit(info_text, (WIDTH // 2 - 190, HEIGHT // 2 + 20))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

                if event.key == pygame.K_r:
                    restart_game()
                    waiting = False   # ✅ EXIT GAME OVER LOOP


def restart_game():
    global snake, direction, change_dir, score, speed, food_pos

    snake = [[200, 200], [180, 200], [160, 200]]
    direction = "RIGHT"
    change_dir = "RIGHT"
    score = 0
    speed = START_SPEED
    food_pos = random_food()

    pygame.mixer.music.play(-1)

# ---------------- GAME DATA ----------------
snake = [[200, 200], [180, 200], [160, 200]]
direction = "RIGHT"
change_dir = "RIGHT"

food_pos = random_food()
score = 0
speed = START_SPEED

# ---------------- MAIN LOOP ----------------
while True:
    clock.tick(speed)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                change_dir = "UP"
            elif event.key == pygame.K_DOWN and direction != "UP":
                change_dir = "DOWN"
            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                change_dir = "LEFT"
            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                change_dir = "RIGHT"

    direction = change_dir
    move_snake()

    if check_collision():
        game_over()

    draw_background()
    draw_snake()
    screen.blit(food_img, food_pos)
    draw_score()

    pygame.display.update()
