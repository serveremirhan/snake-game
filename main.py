import pygame
import random
import sys

pygame.init()

width, height = 740, 464
screen = pygame.display.set_mode((width, height))

speed = 30
fps = 10
clock = pygame.time.Clock()


# --- GÖRSELLERİ YÜKLEME ---
images = {
    # Kafalar
    "UP": pygame.image.load('images/head_up.png'),
    "DOWN": pygame.image.load('images/head_down.png'),
    "LEFT": pygame.image.load('images/head_left.png'),
    "RIGHT": pygame.image.load('images/head_right.png'),
    
    # Gövdeler
    "BODY": pygame.image.load('images/body.png'),
    "BODY_H": pygame.image.load('images/body_horizontal.png'),
    
    # Köşeler
    "TOPLEFT": pygame.image.load('images/body_topleft.png'),
    "TOPRIGHT": pygame.image.load('images/body_topright.png'),
    "BOTTOMLEFT": pygame.image.load('images/body_bottomleft.png'),
    "BOTTOMRIGHT": pygame.image.load('images/body_bottomright.png'),
    
    #Kuyruk
    "TAIL": pygame.image.load('images/tail.png'),
    "TAILUP": pygame.image.load('images/tail_up.png'),
    "TAILRIGHT": pygame.image.load('images/tail_right.png'),
    "TAILLEFT": pygame.image.load('images/tail_left.png'),


    # Diğer
    "APPLE": pygame.image.load('images/apple.png'),
    "BG": pygame.image.load('images/background.png')
}


#sounds
eat_effect = pygame.mixer.Sound('sounds/eat.wav')
level_up = pygame.mixer.Sound('sounds/level_up.wav')
pygame.mixer.music.load('sounds/background.wav')
pygame.mixer.music.play(-1)
font1 = pygame.font.SysFont("consolas", 30)



def game():
    # --- OYUN DEĞİŞKENLERİ ---
    yilan = [
        [360, 240],  # Kafa
        [360, 280],  # Gövde
        [360, 320]   # Kuyruk
    ]
    status = True
    apple_x = random.randint(0, (width - speed) // speed) * speed
    apple_y = random.randint(0, (height - speed) // speed) * speed
    score = 0
    level_sound_played = False
    yon = "UP"

    while status:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                status = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and yon != "DOWN":
                    yon = "UP"
                elif event.key == pygame.K_DOWN and yon != "UP":
                    yon = "DOWN"
                elif event.key == pygame.K_RIGHT and yon != "LEFT":
                    yon = "RIGHT"
                elif event.key == pygame.K_LEFT and yon != "RIGHT":
                    yon = "LEFT" 

        #yılanı ilerletme
        new_head = list(yilan[0])
        if yon == "UP":
            new_head[1] -= speed
        elif yon == "DOWN":
            new_head[1] += speed
        elif yon == "RIGHT":
            new_head[0] += speed
        elif yon == "LEFT":
            new_head[0] -= speed

        #duvar kontrolü
        if new_head[0] < 0 or new_head[0] >= width or new_head[1] < 0 or new_head[1] >= height:
            print(f"Oyun Bitti! Skorun: {score}")
            status = False
            return start_menu()

        # Kendine çarpma kontrolü
        if new_head in yilan:
            print(f"Kendine Çarptın! Skorun: {score}")
            status = False
            return start_menu()

        #yeni kafa ekleme 
        yilan.insert(0, new_head)

        # 3. ELMA YEME KONTROLÜ
        head_rect = pygame.Rect(yilan[0][0], yilan[0][1], speed, speed)
        apple_rect = pygame.Rect(apple_x, apple_y, speed, speed)

        if head_rect.colliderect(apple_rect):
            eat_effect.play()
            score += 5
            # Yeni elma üret
            apple_x = random.randint(0, (width - speed) // speed) * speed
            apple_y = random.randint(0, (height - speed) // speed) * speed
            
            # Level up sesi kontrolü
            if score >= 50 and not level_sound_played:
                level_up.play()
                level_sound_played = True
        else:
            # Elma yenmediyse kuyruğu sil
            yilan.pop()

        #ekrana çizdirme
        screen.blit(images["BG"], (0, 0))        
        for i, parca in enumerate(yilan):
            x, y = parca[0], parca[1]

            #KAFA
            if i == 0:
                screen.blit(images[yon], (x, y))
        
            # KUYRUK
            elif i == len(yilan) - 1:
                if yon == "RIGHT":
                    screen.blit(images["TAILLEFT"], (x, y))
                elif yon == "LEFT":
                    screen.blit(images["TAILRIGHT"], (x, y))
                elif yon == "DOWN":
                    screen.blit(images["TAILUP"], (x, y))
                elif yon == "UP":
                    screen.blit(images["TAIL"], (x, y))

            #GÖVDE
            else:
                onceki_parca = yilan[i - 1]
                sonraki_parca = yilan[i + 1]
                komsular = [
                    (onceki_parca[0] - x, onceki_parca[1] - y),
                    (sonraki_parca[0] - x, sonraki_parca[1] - y)
                ]
                if onceki_parca[0] == x and sonraki_parca[0] == x:
                    screen.blit(images["BODY"], (x, y))
                # Düz Yatay
                elif onceki_parca[1] == y and sonraki_parca[1] == y:
                    screen.blit(images["BODY_H"], (x, y))
                else:
                    if (speed, 0) in komsular and (0, speed) in komsular:
                        screen.blit(images["BOTTOMRIGHT"], (x, y))
                    elif (-speed, 0) in komsular and (0, speed) in komsular:
                        screen.blit(images["BOTTOMLEFT"], (x, y))
                    elif (speed, 0) in komsular and (0, -speed) in komsular:
                        screen.blit(images["TOPRIGHT"], (x, y))
                    elif (-speed, 0) in komsular and (0, -speed) in komsular:
                        screen.blit(images["TOPLEFT"], (x, y))

        # Elmayı ve Skoru çiz
        screen.blit(images["APPLE"], (apple_x, apple_y))
        text = font1.render(f"Score: {score}", True, (0, 0, 0))
        screen.blit(text, (10, 10))

        clock.tick(fps)
        pygame.display.update()

def start_menu():
    status = True
    while status:
        screen.blit(images["BG"], (0,0))
        mouse = pygame.mouse.get_pos()

        play_button = pygame.Rect(300, 300, 140, 50)
        quit_button = pygame.Rect(300, 380, 140, 50)

        pygame.draw.rect(screen, (170,170,170) if play_button.collidepoint(mouse) else (100,100,100), play_button)
        pygame.draw.rect(screen, (170,170,170) if quit_button.collidepoint(mouse) else (100,100,100), quit_button)

        play_text = font1.render("Play", True, (255,255,255))
        quit_text = font1.render("Quit", True, (255,255,255))

        screen.blit(play_text, (335, 305))
        screen.blit(quit_text, (335, 385))

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                if play_button.collidepoint(mouse):
                    game()

                if quit_button.collidepoint(mouse):
                    pygame.quit()
                    sys.exit()

        pygame.display.update()

start_menu()
pygame.quit()