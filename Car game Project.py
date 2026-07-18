import pygame
import random
import time


pygame.init()


WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🚗 Car Racing Game")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 153, 0)
DARK_GRAY = (50, 50, 50)
RED = (200, 0, 0)
BLACK = (0, 0, 0)
ORANGE = (255, 140, 0)
YELLOW = (255, 215, 0)
BLUE = (0, 191, 255)
TREE_GREEN = (34, 139, 34)
BROWN = (139, 69, 19)
FLAME = (255, 69, 0)


font = pygame.font.SysFont("consolas", 28)
clock = pygame.time.Clock()


def draw_track():
    win.fill(GREEN)
    pygame.draw.rect(win, DARK_GRAY, (200, 0, 400, HEIGHT))  # Road
    for i in range(0, HEIGHT, 40):
        pygame.draw.line(win, WHITE, (WIDTH // 2, i), (WIDTH // 2, i + 20), 4)


def draw_trees():
    for y in range(0, HEIGHT, 100):
        pygame.draw.circle(win, TREE_GREEN, (160, y + 30), 20)
        pygame.draw.rect(win, BROWN, (155, y + 50, 10, 20))
        pygame.draw.circle(win, TREE_GREEN, (640, y + 30), 20)
        pygame.draw.rect(win, BROWN, (635, y + 50, 10, 20))


def draw_car(x, y, accelerating=False):
    if accelerating:
        pygame.draw.polygon(win, FLAME, [(x + 10, y + 80), (x + 25, y + 100), (x + 40, y + 80)])
    pygame.draw.rect(win, RED, (x, y, 50, 80))
    pygame.draw.rect(win, BLACK, (x + 10, y + 15, 30, 30))
    for dx in [-5, 45]:
        pygame.draw.rect(win, BLACK, (x + dx, y + 10, 10, 20))
        pygame.draw.rect(win, BLACK, (x + dx, y + 50, 10, 20))

def draw_obstacles(obstacles):
    for obs in obstacles:
        pygame.draw.rect(win, ORANGE, obs)

def draw_coins(coins):
    for coin in coins:
        pygame.draw.circle(win, YELLOW, (coin.centerx, coin.centery), 15)

def show_hud(start, score):
    elapsed = int(time.time() - start)
    time_text = font.render(f"⏱ Time: {elapsed}s", True, WHITE)
    score_text = font.render(f"⭐ Score: {score}", True, WHITE)
    win.blit(time_text, (10, 10))
    win.blit(score_text, (10, 45))
    return elapsed


def show_start_screen():
    win.fill(BLACK)
    title = font.render("🚗 CAR RACING GAME 🚗", True, BLUE)
    start_msg = font.render("Press ENTER to Start", True, WHITE)
    win.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 2 - 50))
    win.blit(start_msg, (WIDTH // 2 - start_msg.get_width() // 2, HEIGHT // 2 + 20))
    pygame.display.update()
    wait_for_enter()

def wait_for_enter():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                return


def game_loop():
    car_x, car_y = 375, 500
    car_speed = 5
    obstacle_speed = 5
    obstacles = []
    coins = []
    score = 0
    last_spawn = time.time()
    last_coin_spawn = time.time()
    start_time = time.time()
    run = True
    game_over = False

    while run:
        clock.tick(60)
        draw_track()
        draw_trees()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        # Movement keys
        keys = pygame.key.get_pressed()
        accelerating = False
        if keys[pygame.K_LEFT] and car_x > 210:
            car_x -= car_speed
        if keys[pygame.K_RIGHT] and car_x + 50 < 590:
            car_x += car_speed
        if keys[pygame.K_UP] and car_y > 0:
            car_y -= car_speed
            accelerating = True
        if keys[pygame.K_DOWN] and car_y + 80 < HEIGHT:
            car_y += car_speed

       
        if time.time() - last_spawn > 2 and len(obstacles) < 2:
            x = random.randint(210, 550)
            obs = pygame.Rect(x, -40, 40, 40)
            obstacles.append(obs)
            last_spawn = time.time()

        
        if time.time() - last_coin_spawn > 3 and len(coins) < 2:
            x = random.randint(220, 570)
            coin = pygame.Rect(x, -30, 30, 30)
            coins.append(coin)
            last_coin_spawn = time.time()

        
        for obs in obstacles[:]:
            obs.y += obstacle_speed
            if obs.y > HEIGHT:
                obstacles.remove(obs)

        
        for coin in coins[:]:
            coin.y += obstacle_speed
            if coin.y > HEIGHT:
                coins.remove(coin)

        draw_obstacles(obstacles)
        draw_coins(coins)
        draw_car(car_x, car_y, accelerating)
        elapsed = show_hud(start_time, score)

        car_rect = pygame.Rect(car_x, car_y, 50, 80)

        for coin in coins[:]:
            if car_rect.colliderect(coin):
                score += 1
                coins.remove(coin)

        
        for obs in obstacles:
            if car_rect.colliderect(obs):
                game_over = True
                run = False

        pygame.display.update()

    
    win.fill(BLACK)
    msg = font.render(f"💥 You Crashed! Score: {score} | Time: {elapsed}s | Press ENTER to Restart", True, RED)
    win.blit(msg, (WIDTH // 2 - msg.get_width() // 2, HEIGHT // 2))
    pygame.display.update()
    wait_for_enter()


show_start_screen()
while True:
    game_loop()
