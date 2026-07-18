import pygame

pygame.init()
pygame.mixer.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 50)

# --- تحميل الأصول ---
background = pygame.transform.scale(pygame.image.load('pygame/background.jpeg'), (SCREEN_WIDTH, SCREEN_HEIGHT))
full_sheet = pygame.image.load('pygame/spritesheet.png').convert_alpha()

# هاد الطريقة غتاخد الصورة كاملة بلا ما تعطي قياسات غالطة
player_img = full_sheet 

pygame.mixer.music.load('pygame/background_music.mp3')
pygame.mixer.music.play(-1)

# --- Classes ---
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = player_img
        self.rect = self.image.get_rect(midbottom=(150, 520))
        self.vel_y = 0
        self.is_jumping = False

    def jump(self):
        if not self.is_jumping:
            self.is_jumping = True
            self.vel_y = -20

    def update(self):
        if self.is_jumping:
            self.vel_y += 1
            self.rect.y += self.vel_y
            if self.rect.bottom >= 520:
                self.rect.bottom = 520
                self.is_jumping = False

class Obstacle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect(midbottom=(850, 520))

    def update(self):
        self.rect.x -= 10
        if self.rect.right < 0: self.rect.x = 850

# --- المتغيرات ---
player = Player()
obstacle = Obstacle()
game_active = True
paused = False
music_muted = False

# --- Loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: pygame.quit(); exit()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_active and not paused: player.jump()
            if event.key == pygame.K_p: paused = not paused 
            if event.key == pygame.K_m: 
                music_muted = not music_muted
                if music_muted: pygame.mixer.music.pause()
                else: pygame.mixer.music.unpause()
        
        if not game_active and event.type == pygame.MOUSEBUTTONDOWN:
            game_active = True
            obstacle.rect.x = 850

    screen.blit(background, (0, 0))

    if game_active and not paused:
        player.update()
        obstacle.update()
        screen.blit(player.image, player.rect)
        screen.blit(obstacle.image, obstacle.rect)
        if player.rect.colliderect(obstacle.rect): game_active = False
    elif paused:
        text = font.render("PAUSED - Press P to Resume", True, (255, 255, 255))
        screen.blit(text, (150, 250))
    else:
        text = font.render("GAME OVER - Click to Replay", True, (255, 255, 255))
        screen.blit(text, (150, 250))

    pygame.display.flip()
    clock.tick(60)