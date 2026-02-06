import asyncio
import pygame
import random
import sys

async def main():
    pygame.init()
    WIDTH, HEIGHT = 900, 550
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Still Alive")

    score_font = pygame.font.SysFont("impact", 50)

    sky2 = pygame.image.load("sky2.png").convert()
    sky2 = pygame.transform.scale(sky2, (900, 460))
    ground = pygame.image.load("ground.png").convert()
    ground = pygame.transform.scale(ground, (900, 275))
    steve = pygame.image.load("steve.png").convert_alpha()
    steve = pygame.transform.scale(steve, (160, 160))
    steve_rect = steve.get_rect()
    game_over = pygame.image.load("game_over.png").convert_alpha()
    game_over = pygame.transform.scale(game_over, (900, 550))
    
    ICON = pygame.image.load("steve.png").convert_alpha()
    pygame.display.set_icon(ICON)

    speed = 7
    sky_x, ground_x = 0, 0
    FLOOR_Y = 360
    steve_x, steve_y = 50, FLOOR_Y
    active = True
    score = 0

    enemies_x = [900, 1300]
    enemy_rects = [pygame.Rect(0, 0, 25, 25) for _ in range(len(enemies_x))] 
    passed_flags = [False, False]

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if active:
                if event.type == pygame.KEYDOWN:  
                    if event.key == pygame.K_UP: 
                        steve_y = 275
                if event.type == pygame.KEYUP:
                    if event.key in [pygame.K_UP, pygame.K_DOWN]: 
                        steve_y = FLOOR_Y
            else:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    active = True
                    enemies_x = [900, 1400]
                    score = 0
                    speed = 7
                    passed_flags = [False, False]

        if active:
            sky_x -= speed * 0.5
            ground_x -= speed
            if sky_x <= -900: sky_x = 0
            if ground_x <= -900: ground_x = 0
            
            steve_rect.topleft = (steve_x, steve_y)

            screen.blit(sky2, (sky_x, 0))
            screen.blit(sky2, (sky_x + 900, 0))
            screen.blit(ground, (ground_x, 460))
            screen.blit(ground, (ground_x + 900, 460))
            screen.blit(steve, steve_rect)

            for i in range(len(enemies_x)):
                enemies_x[i] -= speed
                if enemies_x[i] < -100:
                    enemies_x[i] = random.randint(900, 1600)
                    passed_flags[i] = False

                enemy_rects[i].topleft = (enemies_x[i], FLOOR_Y + 85)
                
                pygame.draw.rect(screen, (0,0,0), enemy_rects[i])

                if enemies_x[i] < steve_x and not passed_flags[i]:
                    score += 1
                    passed_flags[i] = True
                    if score >= 10: speed = 10
                    if score >= 20: speed = 15 
                    if score >= 30: speed = 20   

                if steve_rect.colliderect(enemy_rects[i]):
                    active = False

            score_surf = score_font.render(f'Score: {score}', True, (255, 255, 255))
            screen.blit(score_surf, (WIDTH//2 - 50, 50))

        else:
            screen.blit(game_over, (0, 0))
            score_surf = score_font.render(f'Score: {score}', True, (255, 255, 255))
            screen.blit(score_surf, (WIDTH//2 - 50, 50))

        pygame.display.update()
        clock.tick(60) 
        await asyncio.sleep(0)

asyncio.run(main())