import random

import pygame

pygame.init()
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DUST = (169, 169, 169)
LAVENDER = (210, 200, 240)
MUTED_PURPLE = (165, 148, 205)
GLOW_PURPLE = (240, 232, 255)
DARK_PURPLE = (20, 14, 55)
PURPLE = (110, 98, 155)
BLUE_PURPLE = (38, 28, 92)
DIMLY_ROSE = (140, 120, 148)
ROSE = (210, 185, 195)
DIM_ROSE = (140, 115, 125)
MUTED_ROSE = (200, 160, 165)
DIM_PURPLE = (148, 128, 155)
SOFT_LAVENDER = (185, 165, 195)
BRIGHT_RED = (255, 90, 120)
DARK_RED = (180, 30, 30)
RED_WHITE = (255, 240, 240)
CYAN = (0, 200, 220)
LIGHT_CYAN = (180, 255, 250)

# CONSTANTS
WIDTH = 1672
HEIGHT = 941
SIZE = (WIDTH, HEIGHT)
FLOOR = 941 - 269


class Enemy(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__()
        y_pos = FLOOR
        if type == "fly":
            fly_1_image = pygame.image.load("assets/images/fly1.png").convert_alpha()
            fly_2_image = pygame.image.load("assets/images/fly2.png").convert_alpha()
            fly_1 = pygame.transform.scale_by(fly_1_image, 0.25)
            fly_2 = pygame.transform.scale_by(fly_2_image, 0.25)
            self.frames = [fly_1, fly_2]
            y_pos = FLOOR - 150

        elif type == "rock":
            all_rocks = []
            for i in range(1, 7):
                rock_load = pygame.image.load(
                    f"assets/images/rock{i}.png"
                ).convert_alpha()
                rock_scale = pygame.transform.scale_by(rock_load, 0.25)
                # The append used here puts all the loaded images into the all_rocks list
                all_rocks.append(rock_scale)
            rock_choice = random.choice(all_rocks)
            self.frames = [rock_choice]
            y_pos = FLOOR

        elif type == "golem":
            all_golems = []
            for i in range(1, 11):
                golem_load = pygame.image.load(
                    f"assets/golem_walk/golem{i}.png"
                ).convert_alpha()
                golem_scale = pygame.transform.scale_by(golem_load, 0.4)
                golem_flipped = pygame.transform.flip(golem_scale, True, False)
                all_golems.append(golem_flipped)
            self.frames = all_golems
            y_pos = FLOOR

        elif type == "wood":
            all_woods = []
            for i in range(1, 4):
                wood_load = pygame.image.load(
                    f"assets/images/wood{i}.png"
                ).convert_alpha()
                wood_scale = pygame.transform.scale_by(wood_load, 0.25)
                all_woods.append(wood_scale)
            wood_choice = random.choice(all_woods)
            self.frames = [wood_choice]
            y_pos = FLOOR + 4

        elif type == "bat":
            all_bats = []
            for i in range(1, 7):
                bat_load = pygame.image.load(
                    f"assets/bat_fly/wing{i}.png"
                ).convert_alpha()
                bat_scale = pygame.transform.scale_by(bat_load, 0.3)
                all_bats.append(bat_scale)
            self.frames = all_bats
            y_pos = FLOOR - 150

        elif type == "slime":
            all_slimes = []
            for i in range(1, 5):
                slime_load = pygame.image.load(
                    f"assets/slime_ani/slime{i}.png"
                ).convert_alpha()
                slime_scale = pygame.transform.scale_by(slime_load, 0.3)
                all_slimes.append(slime_scale)
            self.frames = all_slimes
            y_pos = FLOOR + 4

        elif type == "blob":
            all_blobs = []
            for i in range(1, 11):
                blob_load = pygame.image.load(
                    f"assets/blob/blob{i}.png"
                ).convert_alpha()
                blob_scale = pygame.transform.scale_by(blob_load, 0.8)
                blob_flipped = pygame.transform.flip(blob_scale, True, False)
                all_blobs.append(blob_flipped)
            self.frames = all_blobs
            y_pos = FLOOR - 5

        elif type == "dog":
            all_dogs = []
            for i in range(1, 9):
                dog_load = pygame.image.load(
                    f"assets/dogwalk/dogwalk{i}.png"
                ).convert_alpha()
                dog_scale = pygame.transform.scale_by(dog_load, 0.35)
                dog_flipped = pygame.transform.flip(dog_scale, True, False)
                all_dogs.append(dog_flipped)
            self.frames = all_dogs
            y_pos = FLOOR

        elif type == "cat":
            all_cats = []
            for i in range(1, 9):
                cat_load = pygame.image.load(
                    f"assets/catwalk/catwalk{i}.png"
                ).convert_alpha()
                cat_scale = pygame.transform.scale_by(cat_load, 0.35)
                cat_flipped = pygame.transform.flip(cat_scale, True, False)
                all_cats.append(cat_flipped)
            self.frames = all_cats
            y_pos = FLOOR - 5

        elif type == "birdy":
            all_birds = []
            for i in range(1, 8):
                bird_load = pygame.image.load(
                    f"assets/birdwalk/birdwalk{i}.png"
                ).convert_alpha()
                bird_scale = pygame.transform.scale_by(bird_load, 0.7)
                all_birds.append(bird_scale)
            self.frames = all_birds
            y_pos = FLOOR - 2

        elif type == "monster":
            all_monsters = []
            for i in range(1, 13):
                monster_load = pygame.image.load(
                    f"assets/monster/monster{i}.png"
                ).convert_alpha()
                monster_scale = pygame.transform.scale_by(monster_load, 0.5)
                all_monsters.append(monster_scale)
            self.frames = all_monsters
            y_pos = FLOOR + 5

        elif type == "redbat":
            all_rbats = []
            for i in range(1, 5):
                rbat_load = pygame.image.load(
                    f"assets/redbat/rbat{i}.png"
                ).convert_alpha()
                rbat_scale = pygame.transform.scale_by(rbat_load, 0.3)
                rbat_flipped = pygame.transform.flip(rbat_scale, True, False)
                all_rbats.append(rbat_flipped)
            self.frames = all_rbats
            y_pos = FLOOR - 150

        elif type == "mage":
            all_mages = []
            for i in range(1, 8):
                mage_load = pygame.image.load(
                    f"assets/magefloat/idle{i}.png"
                ).convert_alpha()
                mage_scale = pygame.transform.scale_by(mage_load, 0.4)
                mage_flipped = pygame.transform.flip(mage_scale, True, False)
                all_mages.append(mage_flipped)
            self.frames = all_mages
            y_pos = FLOOR - 30

        elif type == "dwarf":
            all_dwarfs = []
            for i in range(1, 9):
                dwarf_load = pygame.image.load(
                    f"assets/dwarf/dwarf{i}.png"
                ).convert_alpha()
                dwarf_scale = pygame.transform.scale_by(dwarf_load, 0.4)
                dwarf_flipped = pygame.transform.flip(dwarf_scale, True, False)
                all_dwarfs.append(dwarf_flipped)
            self.frames = all_dwarfs
            y_pos = FLOOR + 5

        elif type == "firefly":
            all_fireflies = []
            for i in range(1, 3):
                firefly_load = pygame.image.load(
                    f"assets/firefly/firefly{i}.png"
                ).convert_alpha()
                firefly_scale = pygame.transform.scale_by(firefly_load, 0.2)
                firefly_flipped = pygame.transform.flip(firefly_scale, True, False)
                all_fireflies.append(firefly_flipped)
            self.frames = all_fireflies
            y_pos = FLOOR - 150

        self.enemy_index = 0
        self.image = self.frames[self.enemy_index]
        self.rect = self.image.get_rect(midbottom=(random.randint(1700, 2000), y_pos))

    def animation_state(self):
        self.enemy_index += 0.1
        if self.enemy_index >= len(self.frames):
            self.enemy_index = 0
        self.image = self.frames[int(self.enemy_index)]

    def move_enemy(self):
        self.rect.x -= 8
        # Deletes enemies off screen
        if self.rect.right < -100:
            self.kill()

    # Imported from Gemini 1.5 Pro used to reset the enemies for the reset function
    @staticmethod
    def reset(enemy_group):
        enemy_group.empty()

    def update(self):
        self.animation_state()
        self.move_enemy()


class Panda(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.panda_walk = []

        self.panda_walk = []
        for i in range(1, 7):
            pandas = pygame.transform.scale(
                pygame.image.load(f"assets/panda_walk/walk{i}.png").convert_alpha(),
                (70, 98),
            )
            self.panda_walk.append(pandas)
        self.panda_jump = pygame.transform.scale(
            pygame.image.load("assets/panda_walk/walk4.png").convert_alpha(), (70, 98)
        )

        self.panda_jump = pygame.transform.scale(
            pygame.image.load("assets/panda_walk/walk4.png").convert_alpha(), (70, 98)
        )
        # choosing different walk animations
        self.panda_index = 0
        self.image = self.panda_walk[self.panda_index]
        self.rect = self.image.get_rect(midbottom=(200, FLOOR))
        self.gravity = 0
        self.x_vel = 0
        self.jump_sound = pygame.mixer.Sound("assets/audio/jump.mp3")
        self.jump_sound.set_volume(0.4)

    def player_input(self):
        keys = pygame.key.get_pressed()
        self.x_vel = 0
        if game_state == "midgame":
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                self.x_vel = -8
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                self.x_vel = 8
            if keys[pygame.K_SPACE] and self.rect.bottom >= FLOOR:
                self.gravity = -23
                self.jump_sound.play()
        elif game_state == "earlygame":
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                self.x_vel = -9
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                self.x_vel = 9
            if keys[pygame.K_SPACE] and self.rect.bottom >= FLOOR:
                self.gravity = -22
                self.jump_sound.play()
        elif game_state == "endgame":
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                self.x_vel = -6
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                self.x_vel = 6
            if keys[pygame.K_SPACE] and self.rect.bottom >= FLOOR:
                self.gravity = -22
                self.jump_sound.play()
        elif game_state == "victorygame":
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                self.x_vel = -8
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                self.x_vel = 8
            if keys[pygame.K_SPACE] and self.rect.bottom >= FLOOR:
                self.gravity = -22
                self.jump_sound.play()

    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom >= FLOOR:
            self.rect.bottom = FLOOR
            self.gravity = 0

    def bounds(self):
        self.rect.x += self.x_vel
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH

    def panda_animation(self):
        # if the panda's not touching the floor is perm display the jumping animation
        if self.rect.bottom < FLOOR:
            self.image = self.panda_jump
        else:
            # Every 10 frames the panda walk changes if it's moving
            if self.x_vel != 0:
                self.panda_index += 0.1
                # When the panda index is larger than amount in the list
                # reset to list to 0
                if self.panda_index >= len(self.panda_walk):
                    self.panda_index = 0
            else:
                # If the panda just loads walk2
                self.panda_index = 1

            self.image = self.panda_walk[int(self.panda_index)]

    def reset(self):
        self.rect.midbottom = (200, FLOOR)
        self.gravity = 0
        self.x_vel = 0
        self.panda_index = 0

    def update(self):
        self.player_input()
        self.apply_gravity()
        self.bounds()
        self.panda_animation()


# I copied this from the 08-pygame from class regarding the snow class and modified it slightly
class Particle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # chooses random sizes for the particles
        size = random.randint(1, 3)
        self.image = pygame.Surface((size, size))
        self.image.fill(DUST)
        self.rect = self.image.get_rect()

        # randomize the initial location
        self.rect.centerx = random.randrange(0, WIDTH + 1)
        self.rect.centery = random.randrange(0, HEIGHT)

        # choosing random velocities for x and y
        self.y_vel = random.randint(1, 2)
        self.x_vel = random.randint(-3, 3)

    def update(self):
        self.rect.y += self.y_vel
        self.rect.x += self.x_vel

        if self.rect.y > HEIGHT:
            self.rect.centerx = random.randrange(0, WIDTH + 1)
            self.rect.y = random.randrange(-25, 0)


# I used Gemini 1.5 Pro and youtube video on animaions to help implement this
class Death_animation(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.animations = []
        self.is_animating = False
        # I used this loop so there isnt 120 lines of code to load the animation
        for i in range(1, 241):
            # I used Claude Sonnet 4.6 to generate these frames
            frames = pygame.image.load(f"assets/death_ani/death{i}.png").convert_alpha()
            self.animations.append(frames)
        # This add a index tracker and set the image on screen to the first animation frame
        self.current_animation = 0
        self.image = self.animations[self.current_animation]
        # Create a rectangle for the animation frames and ensure that whole screen is covered
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

    def animate(self):
        # This allows the code to call "animation.animate()" which sets the code to true exactly when theres a collision
        # Refreshes the animation to the first frame
        self.current_animation = 0
        self.image = self.animations[0]
        self.is_animating = True

    def update(self):
        # Control the speed of the animation
        if self.is_animating:
            self.current_animation += 2
            # Checks if the index counter has hit or exceeded the limit of our 240-frame list length.
            # When is finishes the screen freezes on the final screen because when changing game states the screen will blink
            # # It sets the tracker back to false so the animation doesn't loop endlessly and changes game states
            if self.current_animation >= len(self.animations):
                self.current_animation = len(self.animations) - 1
                self.is_animating = False
            # Converts the frames list into whole interagers because python crashes with there is a decimal
            self.image = self.animations[int(self.current_animation)]


# I used Gemini 1.5 Pro and youtube video on animaions to help implement this
class Midgame_animation(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.animations = []
        self.is_animating = False
        for i in range(1, 241):
            # I used Claude Sonnet 4.6 to generate these frames
            frames = pygame.image.load(f"assets/midgame_ani/win{i}.png").convert_alpha()
            self.animations.append(frames)
        self.current_animation = 0
        self.image = self.animations[self.current_animation]
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

    def animate(self):
        self.current_animation = 0
        self.image = self.animations[0]
        self.is_animating = True

    def update(self):
        if self.is_animating:
            self.current_animation += 2
            if self.current_animation >= len(self.animations):
                self.current_animation = len(self.animations) - 1
                self.is_animating = False
            self.image = self.animations[int(self.current_animation)]


# I used Gemini 1.5 Pro and youtube video on animaions to help implement this
class Middeath_animation(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.animations = []
        self.is_animating = False
        for i in range(1, 241):
            # I used Claude Sonnet 4.6 to generate these frames
            frames = pygame.image.load(
                f"assets/middeath_ani/windeath{i}.png"
            ).convert_alpha()
            self.animations.append(frames)

        self.current_animation = 0
        self.image = self.animations[self.current_animation]

        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

    def animate(self):
        self.current_animation = 0
        self.image = self.animations[0]
        self.is_animating = True

    def update(self):
        if self.is_animating:
            self.current_animation += 2
            if self.current_animation >= len(self.animations):
                self.current_animation = len(self.animations) - 1
                self.is_animating = False

            self.image = self.animations[int(self.current_animation)]


# I used Gemini 1.5 Pro and youtube video on animaions to help implement this
class Endgame_animation(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.animations = []
        self.is_animating = False
        for i in range(1, 481):
            # I used Claude Sonnet 4.6 to generate these frames
            frames = pygame.image.load(
                f"assets/endgame_ani/endgametrans{i}.png"
            ).convert_alpha()
            self.animations.append(frames)
        self.current_animation = 0
        self.image = self.animations[self.current_animation]
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

    def animate(self):

        self.current_animation = 0
        self.image = self.animations[0]
        self.is_animating = True

    def update(self):
        # Control the speed of the animation
        if self.is_animating:
            self.current_animation += 2
            if self.current_animation >= len(self.animations):
                self.current_animation = len(self.animations) - 1
                self.is_animating = False
            self.image = self.animations[int(self.current_animation)]


# I used Gemini 1.5 Pro and youtube video on animaions to help implement this
class Enddeath_animation(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.animations = []
        self.is_animating = False
        for i in range(1, 241):
            # I used Claude Sonnet 4.6 to generate these frames
            frames = pygame.image.load(
                f"assets/endgame_death/deathtrans{i}.png"
            ).convert_alpha()
            self.animations.append(frames)
        self.current_animation = 0
        self.image = self.animations[self.current_animation]
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

    def animate(self):
        self.current_animation = 0
        self.image = self.animations[0]
        self.is_animating = True

    def update(self):
        # Control the speed of the animation
        if self.is_animating:
            self.current_animation += 2
            if self.current_animation >= len(self.animations):
                self.current_animation = len(self.animations) - 1
                self.is_animating = False
            self.image = self.animations[int(self.current_animation)]


# I used Gemini 1.5 Pro and youtube video on animaions to help implement this
class Victorygame_animation(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.animations = []
        self.is_animating = False
        for i in range(1, 241):
            # I used Claude Sonnet 4.6 to generate these frames
            frames = pygame.image.load(
                f"assets/victory_ani/victorytrans{i}.png"
            ).convert_alpha()
            self.animations.append(frames)
        self.current_animation = 0
        self.image = self.animations[self.current_animation]
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

    def animate(self):
        self.current_animation = 0
        self.image = self.animations[0]
        self.is_animating = True

    def update(self):
        # Control the speed of the animation
        if self.is_animating:
            self.current_animation += 2
            if self.current_animation >= len(self.animations):
                self.current_animation = len(self.animations) - 1
                self.is_animating = False
            self.image = self.animations[int(self.current_animation)]


# I used Gemini 1.5 Pro and youtube video on animaions to help implement this
class Victorydeath_animation(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.animations = []
        self.is_animating = False
        for i in range(1, 181):
            # I used Claude Sonnet 4.6 to generate these frames
            frames = pygame.image.load(
                f"assets/victorydeath_ani/greendeath{i}.png"
            ).convert_alpha()
            self.animations.append(frames)
        self.current_animation = 0
        self.image = self.animations[self.current_animation]
        self.rect = self.image.get_rect()
        self.rect.center = [pos_x, pos_y]

    def animate(self):
        self.current_animation = 0
        self.image = self.animations[0]
        self.is_animating = True

    def update(self):
        # Control the speed of the animation
        if self.is_animating:
            self.current_animation += 2
            if self.current_animation >= len(self.animations):
                self.current_animation = len(self.animations) - 1
                self.is_animating = False
            self.image = self.animations[int(self.current_animation)]


# ----------------------FUNCTIONS----------------------


# Score function
def display_score():
    current_time = int(pygame.time.get_ticks() - start_time) // 1000
    score_surf = score_display_font.render(
        f"S c o r e :   {current_time}", False, SOFT_LAVENDER
    )
    score_rect = score_surf.get_rect(center=(WIDTH // 2, FLOOR + (HEIGHT - FLOOR) // 2))
    screen.blit(score_surf, score_rect)
    return current_time


# Game Reset
def restart():
    global start_time, FLOOR
    FLOOR = 941 - 269
    # The following two lines are imported from Gemini 1.5 Pro used to reset the enemies and panda classes
    panda.sprite.reset()
    Enemy.reset(enemy_group)
    start_time = pygame.time.get_ticks()
    death_music.fadeout(300)


# Collision
def sprite_collisions():
    if pygame.sprite.spritecollide(panda.sprite, enemy_group, False):
        animation.rect.center = (WIDTH // 2, HEIGHT // 2)
        return True
    return False


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Panda Run")
clock = pygame.time.Clock()
running = True
start_time = 0
score = 0
# Create game states
game_state = "menu"
# ----------------------Fonts----------------------
# MAIN TITLE
title_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 150)
title_font.set_bold(True)
subtitle_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 25)
# Menu items
menu_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 35)
# Control items
control_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 20)
# DEATH
death_font = pygame.font.Font("assets/font/Metamorphous-Regular.ttf", 135)
# Final score
death1_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 22)
# Final score display
score_display_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 42)
# Retry and back to menu font
retry_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 32)
# death screen instructions
instruction_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 18)
# mid game text
midgame_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 70)
midgame_font.set_bold(True)
# end game text
endgame_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 70)
endgame_font.set_bold(True)
# victory game text
victorygame_font = pygame.font.Font("assets/font/Cinzel-VariableFont_wght.ttf", 70)
victorygame_font.set_bold(True)

# ----------------------Menu screen----------------------
# Menu background
menu_background_image = pygame.image.load("assets/images/menu.png").convert()
menu_bg_rect = menu_background_image.get_rect(topleft=(0, 0))
# Title text
title_surf = title_font.render("BAMBOO RUNNERS", False, GLOW_PURPLE)
title_surf_rect = title_surf.get_rect(center=(WIDTH // 2, 170))
# Subtitle text
subtitle_surf = subtitle_font.render(
    "———————————    T  H  E    E  N  D  L  E  S  S     F  O  R  E  S  T    ———————————",
    False,
    MUTED_PURPLE,
)
subtitle_surf_rect = subtitle_surf.get_rect(center=(WIDTH // 2, 80))
subtitle2_surf = subtitle_font.render(
    "——————————————————————         ——————————————————————", False, MUTED_PURPLE
)
subtitle2_surf_rect = subtitle2_surf.get_rect(center=(WIDTH // 2, 240))
# Panda mascot of game
homepanda_surf = pygame.image.load("assets/images/homepanda.png").convert_alpha()
homepanda_surf = pygame.transform.scale_by(homepanda_surf, 0.5)
homepanda_rect = homepanda_surf.get_rect(center=(WIDTH // 2, 450))
# Click to begin text
start_surf = menu_font.render("CLICK TO START", False, MUTED_PURPLE)
start_rect = start_surf.get_rect(center=(WIDTH // 2, 600))
# glowing text
hover_surf = menu_font.render("CLICK TO START", False, GLOW_PURPLE)
hover_rect = hover_surf.get_rect(center=(WIDTH // 2, 600))
# Controls screen
control_surf = menu_font.render("CONTROLS", False, MUTED_PURPLE)
control_rect = control_surf.get_rect(center=(WIDTH // 2, 670))
# glowing text
hover2_surf = menu_font.render("CONTROLS", False, GLOW_PURPLE)
hover2_rect = hover2_surf.get_rect(center=(WIDTH // 2, 670))
# quit game
quit_surf = menu_font.render("QUIT GAME", False, MUTED_PURPLE)
quit_rect = quit_surf.get_rect(center=(WIDTH // 2, 740))
# glowing text
hover3_surf = menu_font.render("QUIT GAME", False, GLOW_PURPLE)
hover3_rect = hover3_surf.get_rect(center=(WIDTH // 2, 740))
# ----------------------Controls screen----------------------
controlscreen_surf = menu_font.render(" C O N T R O L S ", False, GLOW_PURPLE)
controlscreen_surf_rect = controlscreen_surf.get_rect(center=(WIDTH // 2, 270))

# Set params for control text
LEFT_X = WIDTH // 2 - 300
RIGHT_X = WIDTH // 2 + 300

# 1
control1_action = control_font.render("MOVE LEFT", False, PURPLE)
control1_action_rect = control1_action.get_rect(midleft=(LEFT_X, 370))
control1_key = control_font.render("A  /  <-", False, MUTED_PURPLE)
control1_key_rect = control1_key.get_rect(midright=(RIGHT_X, 370))

# 2
control2_action = control_font.render("MOVE RIGHT", False, PURPLE)
control2_action_rect = control2_action.get_rect(midleft=(LEFT_X, 430))
control2_key = control_font.render("D  /  ->", False, MUTED_PURPLE)
control2_key_rect = control2_key.get_rect(midright=(RIGHT_X, 430))

# 3
control3_action = control_font.render("RETURN TO MENU", False, PURPLE)
control3_action_rect = control3_action.get_rect(midleft=(LEFT_X, 490))
control3_key = control_font.render("ESC", False, MUTED_PURPLE)
control3_key_rect = control3_key.get_rect(midright=(RIGHT_X, 490))

# 4
control4_action = control_font.render("CLOSE CONTROLS", False, PURPLE)
control4_action_rect = control4_action.get_rect(midleft=(LEFT_X, 550))
control4_key = control_font.render("SPACE  /  ESC", False, MUTED_PURPLE)
control4_key_rect = control4_key.get_rect(midright=(RIGHT_X, 550))

# Exit
control5_action = subtitle_font.render(
    "S P A C E  /  E S C  T O  C L O S E", False, BLUE_PURPLE
)
control5_action_rect = control5_action.get_rect(center=(WIDTH // 2, 665))
control5_hover = subtitle_font.render(
    "S P A C E  /  E S C  T O  C L O S E", False, PURPLE
)
control5_hover_rect = control5_hover.get_rect(center=(WIDTH // 2, 665))
# ----------------------Death screen----------------------
death_screen = pygame.image.load("assets/death_ani/death240.png")
death_screen_rect = death_screen.get_rect(center=(WIDTH // 2, HEIGHT // 2))
# text you died
dead_surf = death_font.render("Y O U  D I E D", False, ROSE)
dead_rect = dead_surf.get_rect(center=(WIDTH // 2, 320))
# 1
delement1_surf = death1_font.render("F I N A L  S C O R E", False, DIM_PURPLE)
delement1_rect = delement1_surf.get_rect(center=(WIDTH // 2, 475))
# 2
retry_surf = retry_font.render("R E T R Y", False, DIM_ROSE)
retry_rect = retry_surf.get_rect(center=(WIDTH // 2 - 120, 610))
retry_hover_surf = retry_font.render("R E T R Y", False, ROSE)
retry_hover_rect = retry_surf.get_rect(center=(WIDTH // 2 - 120, 610))
# 3
backtomenu_surf = retry_font.render("M E N U", False, PURPLE)
backtomenu_rect = backtomenu_surf.get_rect(center=(WIDTH // 2 + 120, 610))
backtomenu_hover_surf = retry_font.render("M E N U", False, GLOW_PURPLE)
backtomenu_hover_rect = backtomenu_surf.get_rect(center=(WIDTH // 2 + 120, 610))
# 4
instructions_surf = instruction_font.render(
    "S P A C E  T O  R E T R Y   /   E S C  F O R  M E N U", False, DIMLY_ROSE
)
instructions_rect = instructions_surf.get_rect(center=(WIDTH // 2, 680))


# Death animation class
death_animation = pygame.sprite.Group()
animation = Death_animation(WIDTH // 2, HEIGHT // 2)
death_animation.add(animation)
# Mid game animation class
midgame_animation = pygame.sprite.Group()
midanimation = Midgame_animation(WIDTH // 2, HEIGHT // 2)
midgame_animation.add(midanimation)
# Mid death animation
middeath_animation = pygame.sprite.Group()
middeathanimation = Middeath_animation(WIDTH // 2, HEIGHT // 2)
middeath_animation.add(middeathanimation)
# End game animation
endgame_animation = pygame.sprite.Group()
endgameanimation = Endgame_animation(WIDTH // 2, HEIGHT // 2)
endgame_animation.add(endgameanimation)
# End death animation
enddeath_animation = pygame.sprite.Group()
enddeathanimation = Enddeath_animation(WIDTH // 2, HEIGHT // 2)
enddeath_animation.add(enddeathanimation)
# Victory game animation
victorygame_animation = pygame.sprite.Group()
victorygameanimation = Victorygame_animation(WIDTH // 2, HEIGHT // 2)
victorygame_animation.add(victorygameanimation)
# Victory death animation
victorydeath_animation = pygame.sprite.Group()
victorydeathanimation = Victorydeath_animation(WIDTH // 2, HEIGHT // 2)
victorydeath_animation.add(victorydeathanimation)

# Panda class
panda = pygame.sprite.GroupSingle()
panda.add(Panda())

# Enemy class
enemy_group = pygame.sprite.Group()

# Particle class
particle_group = pygame.sprite.Group()
for _ in range(500):
    particle_group.add(Particle())

# Music
menu_music = pygame.mixer.Sound("assets/audio/menu.mp3")
menu_music.set_volume(0.4)
midgame_music = pygame.mixer.Sound("assets/audio/midgame.mp3")
midgame_music.set_volume(0.6)
endgame_music = pygame.mixer.Sound("assets/audio/endgame.mp3")
endgame_music.set_volume(0.8)
death_music = pygame.mixer.Sound("assets/audio/death.mp3")
death_music.set_volume(0.6)
victory_music = pygame.mixer.Sound("assets/audio/victory.mp3")
victory_music.set_volume(0.6)

# ----------------------Earlygame screen----------------------
background_surf = pygame.image.load("assets/images/background.png").convert()
floor_surf = pygame.image.load("assets/images/floor.png").convert()
floor_surf = pygame.transform.scale(floor_surf, (WIDTH, 268.5))

# ----------------------Midgame screen----------------------
midbackground_surf = pygame.image.load("assets/midgame_ani/win240.png").convert()
midgame_text_surf = midgame_font.render(
    "T H E   S C R E A M S   G R O W", False, PURPLE
)
midgame_text_rect = midgame_text_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
midgame_text_surf1 = midgame_font.render(
    "T H E   S C R E A M S   G R O W", False, GLOW_PURPLE
)
midgame_text_rect2 = midgame_text_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
middeath_background_surf = pygame.image.load(
    "assets/middeath_ani/windeath240.png"
).convert()

# ----------------------Endgame screen----------------------
endgamedeath_surf = pygame.image.load(
    "assets/endgame_death/deathtrans240.png"
).convert()
endgamedeath_surf = pygame.transform.scale(endgamedeath_surf, (WIDTH, HEIGHT))
endgame_surf = pygame.image.load("assets/endgame_ani/endgametrans480.png").convert()
endgame_surf = pygame.transform.scale(endgame_surf, (WIDTH, HEIGHT))
endgame_text_surf = endgame_font.render(
    "T H E   B L O O D   M O O N   R I S E S ", False, DARK_RED
)
endgame_text_rect = endgame_text_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
endgame_text_surf1 = endgame_font.render(
    "T H E   B L O O D   M O O N   R I S E S ", False, RED_WHITE
)
endgame_text_rect2 = endgame_text_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))

# ----------------------Victorygame screen----------------------
victorygame_surf = pygame.image.load("assets/victory_ani/victorytrans240.png").convert()
victorygame_surf = pygame.transform.scale(victorygame_surf, (WIDTH, HEIGHT))
victorygamedeath_surf = pygame.image.load(
    "assets/victorydeath_ani/greendeath180.png"
).convert()
victorygamedeath_surf = pygame.transform.scale(victorygamedeath_surf, (WIDTH, HEIGHT))
victorygame_text_surf = victorygame_font.render(
    "T H E   N I G H T M A R E   E N D S", False, CYAN
)
victorygame_text_rect = victorygame_text_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
victorygame_text_surf1 = victorygame_font.render(
    "T H E   N I G H T M A R E   E N D S", False, LIGHT_CYAN
)
victorygame_text_rect2 = victorygame_text_surf.get_rect(
    center=(WIDTH // 2, HEIGHT // 2)
)


# Enemy spawn timer
enemy_timer = pygame.USEREVENT + 1
pygame.time.set_timer(enemy_timer, 2000)

# Main game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # ----------------------Menu process----------------------
        if game_state == "menu":
            if event.type == pygame.MOUSEBUTTONDOWN:
                if hover_rect.collidepoint(event.pos):
                    restart()
                    game_state = "earlygame"
                    # skips the checking the whole loop and instantly goes to the tops of the loop
                if hover2_rect.collidepoint(event.pos):
                    game_state = "control"
                if hover3_rect.collidepoint(event.pos):
                    running = False
        # ----------------------Control process----------------------
        elif game_state == "control":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_SPACE:
                    game_state = "menu"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if control5_hover_rect.collidepoint(event.pos):
                    game_state = "menu"
        # ----------------------Game process----------------------
        elif game_state == "earlygame":
            if event.type == enemy_timer:
                # The following logic was created using the help of Gemini 1.5 Pro
                # picks random number from 0,1,2 -> 1,2 is true and 0 is false
                # this lowers the chance of a fly being spawned
                spawn_chance = random.randint(0, 100)
                if spawn_chance <= 80:
                    enemy_group.add(Enemy("rock"))
                else:
                    enemy_group.add(Enemy("fly"))

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"
                    score = 0
            if score >= 25 and game_state == "earlygame":
                menu_music.fadeout(1900)
                Enemy.reset(enemy_group)
                panda.sprite.reset()
                midanimation.animate()
                game_state = "midgametrans"

        # ----------------------Death process----------------------
        elif game_state == "dead":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    restart()
                    game_state = "earlygame"
                elif event.key == pygame.K_ESCAPE:
                    restart()
                    game_state = "menu"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if retry_rect.collidepoint(event.pos):
                    restart()
                    game_state = "earlygame"
                elif backtomenu_rect.collidepoint(event.pos):
                    restart()
                    game_state = "menu"

        # ----------------------Midgame process----------------------
        elif game_state == "midgame":
            if event.type == enemy_timer:
                spawn_chance = random.randint(0, 100)
                if spawn_chance <= 30:
                    enemy_group.add(Enemy("bat"))
                elif spawn_chance <= 60:
                    enemy_group.add(Enemy("blob"))
                elif spawn_chance <= 80:
                    enemy_group.add(Enemy("golem"))
                elif spawn_chance <= 100:
                    enemy_group.add(Enemy("slime"))

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"
                    score = 0

            if score >= 60 and game_state == "midgame":
                midgame_music.fadeout(3300)
                Enemy.reset(enemy_group)
                panda.sprite.reset()
                endgameanimation.animate()
                game_state = "endgametrans"

        # ----------------------Middeath process----------------------
        elif game_state == "midgame death":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    restart()
                    game_state = "earlygame"
                    score = 0
                elif event.key == pygame.K_ESCAPE:
                    restart()
                    game_state = "menu"
                    score = 0
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if retry_rect.collidepoint(event.pos):
                    restart()
                    game_state = "earlygame"
                    score = 0
                elif backtomenu_rect.collidepoint(event.pos):
                    restart()
                    game_state = "menu"
                    score = 0

        # ----------------------Endgame process---------------------
        elif game_state == "endgame":
            if event.type == enemy_timer:
                spawn_chance = random.randint(0, 100)
                if spawn_chance <= 20:
                    enemy_group.add(Enemy("birdy"))
                elif spawn_chance <= 40:
                    enemy_group.add(Enemy("redbat"))
                elif spawn_chance <= 60:
                    enemy_group.add(Enemy("golem"))
                elif spawn_chance <= 97:
                    enemy_group.add(Enemy("wood"))
                elif spawn_chance <= 100:
                    enemy_group.add(Enemy("monster"))

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"
                    score = 0

            if score >= 100 and game_state == "endgame":
                endgame_music.fadeout(1900)
                Enemy.reset(enemy_group)
                panda.sprite.reset()
                victorygameanimation.animate()
                game_state = "victorytrans"

        # ----------------------Enddeath process----------------------
        elif game_state == "endgame death":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    restart()
                    game_state = "earlygame"
                    score = 0
                elif event.key == pygame.K_ESCAPE:
                    restart()
                    game_state = "menu"
                    score = 0
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if retry_rect.collidepoint(event.pos):
                    restart()
                    game_state = "earlygame"
                    score = 0
                elif backtomenu_rect.collidepoint(event.pos):
                    restart()
                    game_state = "menu"
                    score = 0

        # ----------------------Victorygame process---------------------
        elif game_state == "victorygame":
            if event.type == enemy_timer:
                spawn_chance = random.randint(0, 100)
                if spawn_chance <= 20:
                    enemy_group.add(Enemy("cat"))
                elif spawn_chance <= 40:
                    enemy_group.add(Enemy("dog"))
                elif spawn_chance <= 60:
                    enemy_group.add(Enemy("mage"))
                elif spawn_chance <= 80:
                    enemy_group.add(Enemy("dwarf"))
                elif spawn_chance <= 100:
                    enemy_group.add(Enemy("firefly"))

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"
                    score = 0

        # ----------------------Enddeath process----------------------
        elif game_state == "victorygame death":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    restart()
                    game_state = "earlygame"
                    score = 0
                elif event.key == pygame.K_ESCAPE:
                    restart()
                    game_state = "menu"
                    score = 0
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if retry_rect.collidepoint(event.pos):
                    restart()
                    game_state = "earlygame"
                    score = 0
                elif backtomenu_rect.collidepoint(event.pos):
                    restart()
                    game_state = "menu"
                    score = 0

    # GAME SURFACES
    # ----------------------Menu screen----------------------
    if game_state == "menu":
        death_music.fadeout(300)
        victory_music.fadeout(500)
        midgame_music.fadeout(500)
        endgame_music.fadeout(500)
        # Gemini 1.5 Pro add the follwing line before all the sound loops because
        # the code was not playing the jump sound when there was other music
        # this was to prevents the music from constantly restarting
        #  so the mixer stops being repeatedly reset and jump sounds actually play
        if not pygame.mixer.get_busy():
            menu_music.play(loops=-1)
        screen.blit(menu_background_image, menu_bg_rect)
        particle_group.update()
        particle_group.draw(screen)
        screen.blit(title_surf, title_surf_rect)
        screen.blit(subtitle_surf, subtitle_surf_rect)
        screen.blit(subtitle2_surf, subtitle2_surf_rect)
        mouse_pos = pygame.mouse.get_pos()
        # Start
        if start_rect.collidepoint(mouse_pos):
            screen.blit(hover_surf, hover_rect)
        else:
            screen.blit(start_surf, start_rect)
        # Controls
        if control_rect.collidepoint(mouse_pos):
            screen.blit(hover2_surf, hover2_rect)
        else:
            screen.blit(control_surf, control_rect)
        # Quit
        if quit_rect.collidepoint(mouse_pos):
            screen.blit(hover3_surf, hover3_rect)
        else:
            screen.blit(quit_surf, quit_rect)

        # Copied from Gemini 1.5 Pro to make a diamond
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2, 240 - 8),
                (WIDTH // 2 + 6, 240),
                (WIDTH // 2, 240 + 8),
                (WIDTH // 2 - 6, 240),
            ],
        )
        # Mascot
        screen.blit(homepanda_surf, homepanda_rect)
    # ----------------------Control screen----------------------
    elif game_state == "control":
        if not pygame.mixer.get_busy():
            menu_music.play(loops=-1)
        screen.blit(menu_background_image, menu_bg_rect)
        particle_group.update()
        particle_group.draw(screen)
        # Rectangle
        pygame.draw.rect(screen, DARK_PURPLE, (300, 200, 1072, 541), border_radius=4)
        pygame.draw.rect(
            screen,
            GLOW_PURPLE,
            (300, 200, 1072, 541),
            width=1,
            border_radius=4,
        )
        screen.blit(controlscreen_surf, controlscreen_surf_rect)
        screen.blit(controlscreen_surf, controlscreen_surf_rect)

        screen.blit(control1_action, control1_action_rect)
        screen.blit(control1_key, control1_key_rect)

        screen.blit(control2_action, control2_action_rect)
        screen.blit(control2_key, control2_key_rect)

        screen.blit(control3_key, control3_key_rect)
        screen.blit(control3_action, control3_action_rect)

        screen.blit(control4_key, control4_key_rect)
        screen.blit(control4_action, control4_action_rect)

        mouse_pos = pygame.mouse.get_pos()
        if control5_action_rect.collidepoint(mouse_pos):
            screen.blit(control5_hover, control5_hover_rect)
        else:
            screen.blit(control5_action, control5_action_rect)

        # Control screen elements
        # Copied from Gemini 1.5 Pro to make a diamond
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (RIGHT_X - 140, 270 - 8),
                (RIGHT_X - 140 + 6, 270),
                (RIGHT_X - 140, 270 + 8),
                (RIGHT_X - 140 - 6, 270),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (LEFT_X + 140, 270 - 8),
                (LEFT_X + 140 + 6, 270),
                (LEFT_X + 140, 270 + 8),
                (LEFT_X + 140 - 6, 270),
            ],
        )
        pygame.draw.line(screen, PURPLE, (LEFT_X - 100, 320), (RIGHT_X + 100, 320))
        pygame.draw.line(screen, PURPLE, (LEFT_X - 100, 600), (RIGHT_X + 100, 600))
        # control elements
        pygame.draw.line(screen, MUTED_PURPLE, (LEFT_X + 120, 370), (RIGHT_X - 70, 370))
        pygame.draw.line(screen, MUTED_PURPLE, (LEFT_X + 140, 430), (RIGHT_X - 70, 430))
        pygame.draw.line(screen, MUTED_PURPLE, (LEFT_X + 195, 490), (RIGHT_X - 50, 490))
        pygame.draw.line(
            screen, MUTED_PURPLE, (LEFT_X + 195, 550), (RIGHT_X - 135, 550)
        )
    # ----------------------Game screen----------------------
    elif game_state == "earlygame":
        if not pygame.mixer.get_busy():
            menu_music.play(loops=-1)
        screen.blit(background_surf, (0, 0))
        screen.blit(floor_surf, (0, FLOOR))

        particle_group.update()
        particle_group.draw(screen)

        # Player update and draw
        panda.update()
        panda.draw(screen)
        # Enemy update and draw
        enemy_group.update()
        enemy_group.draw(screen)

        score = display_score()
        if game_state in "earlygame" and sprite_collisions():
            death_music.play()
            animation.animate()
            game_state = "dying"
    # ----------------------Dying animation screen----------------------
    elif game_state == "dying":
        menu_music.fadeout(500)
        death_animation.update()
        death_animation.draw(screen)

        if not animation.is_animating:
            game_state = "dead"
    # ----------------------Death screen----------------------
    elif game_state == "dead":
        screen.blit(death_screen, death_screen_rect)
        screen.blit(dead_surf, dead_rect)
        pygame.draw.line(
            screen, MUTED_PURPLE, (WIDTH // 2 - 60, 430), (WIDTH // 2 - 160, 430)
        )
        pygame.draw.line(
            screen, MUTED_PURPLE, (WIDTH // 2 + 60, 430), (WIDTH // 2 + 160, 430)
        )
        # Copied from Gemini 1.5 Pro  to make a diamond
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2, 430 - 8),
                (WIDTH // 2 + 6, 430),
                (WIDTH // 2, 430 + 8),
                (WIDTH // 2 - 6, 430),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 - 30, 430 - 5),
                (WIDTH // 2 - 30 + 4, 430),
                (WIDTH // 2 - 30, 430 + 5),
                (WIDTH // 2 - 30 - 4, 430),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 + 30, 430 - 5),
                (WIDTH // 2 + 30 + 4, 430),
                (WIDTH // 2 + 30, 430 + 5),
                (WIDTH // 2 + 30 - 4, 430),
            ],
        )

        screen.blit(delement1_surf, delement1_rect)
        score_final = score_display_font.render(f"{score}", False, SOFT_LAVENDER)
        score_final_rect = score_final.get_rect(center=(WIDTH // 2, 520))

        screen.blit(score_final, score_final_rect)
        mouse_pos = pygame.mouse.get_pos()
        # Retry

        if retry_rect.collidepoint(mouse_pos):
            screen.blit(retry_hover_surf, retry_rect)
        else:
            screen.blit(retry_surf, retry_rect)
        # backtomenu
        if backtomenu_rect.collidepoint(mouse_pos):
            screen.blit(backtomenu_hover_surf, backtomenu_rect)
        else:
            screen.blit(backtomenu_surf, backtomenu_rect)

        pygame.draw.polygon(
            screen,
            ROSE,
            [
                (WIDTH // 2 - 215, 610 - 8),
                (WIDTH // 2 - 215 + 6, 610),
                (WIDTH // 2 - 215, 610 + 8),
                (WIDTH // 2 - 215 - 6, 610),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 + 215, 610 - 8),
                (WIDTH // 2 + 215 + 6, 610),
                (WIDTH // 2 + 215, 610 + 8),
                (WIDTH // 2 + 215 - 6, 610),
            ],
        )
        screen.blit(instructions_surf, instructions_rect)
    # ----------------------Midgame transition screen----------------------
    elif game_state == "midgametrans":
        midgame_animation.update()
        midgame_animation.draw(screen)

        if not midanimation.is_animating:
            # Imported the following 2 lines from Gemini 1.5 Pro
            # The "midbackground_surf" has a different floor level than "background_surf"
            FLOOR = 941 - 225
            panda.sprite.rect.bottom = FLOOR
            game_state = "midgame"
    # ----------------------Midgame screen----------------------
    elif game_state == "midgame":
        if not pygame.mixer.get_busy():
            midgame_music.play(loops=-1)
        screen.blit(midbackground_surf, (0, 0))
        particle_group.update()
        particle_group.draw(screen)

        time_passed = score - 27
        # the following if statment was implemented with the help of Gemini 1.5 Pro to create a
        # blinking effect on the text
        if time_passed <= 3:
            screen.blit(midgame_text_surf, midgame_text_rect)
        elif time_passed <= 5:
            # this changes the games ticks system from counting 1 every millisecond
            # to 1 every 250 milliseconds or 4 times per second to inccrease the speed of blink
            # The % 2 checks the reminder of the value // by 2 and if it equals 0 (even number)
            # it returns True and prints the first image, and if its 1 (odd number)
            # it returns False and prints the second image
            if (pygame.time.get_ticks() // 200) % 2 == 0:
                screen.blit(midgame_text_surf, midgame_text_rect)
            else:
                screen.blit(midgame_text_surf1, midgame_text_rect2)

        # Player update and draw
        panda.update()
        panda.draw(screen)

        # Enemy update and draw
        enemy_group.update()
        enemy_group.draw(screen)

        score = display_score()
        if game_state in "midgame" and sprite_collisions():
            death_music.play()
            middeathanimation.animate()
            game_state = "middying"
    # ----------------------Midgame dying animation screen----------------------
    elif game_state == "middying":
        midgame_music.fadeout(500)
        middeath_animation.update()
        middeath_animation.draw(screen)

        if not middeathanimation.is_animating:
            game_state = "midgame death"
    # ----------------------Middeath screen----------------------
    elif game_state == "midgame death":
        screen.blit(middeath_background_surf, (0, 0))
        screen.blit(dead_surf, dead_rect)
        pygame.draw.line(
            screen, MUTED_PURPLE, (WIDTH // 2 - 60, 430), (WIDTH // 2 - 160, 430)
        )
        pygame.draw.line(
            screen, MUTED_PURPLE, (WIDTH // 2 + 60, 430), (WIDTH // 2 + 160, 430)
        )
        # Copied from Gemini 1.5 Pro to make a diamond
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2, 430 - 8),
                (WIDTH // 2 + 6, 430),
                (WIDTH // 2, 430 + 8),
                (WIDTH // 2 - 6, 430),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 - 30, 430 - 5),
                (WIDTH // 2 - 30 + 4, 430),
                (WIDTH // 2 - 30, 430 + 5),
                (WIDTH // 2 - 30 - 4, 430),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 + 30, 430 - 5),
                (WIDTH // 2 + 30 + 4, 430),
                (WIDTH // 2 + 30, 430 + 5),
                (WIDTH // 2 + 30 - 4, 430),
            ],
        )

        screen.blit(delement1_surf, delement1_rect)
        score_final = score_display_font.render(f"{score}", False, SOFT_LAVENDER)
        score_final_rect = score_final.get_rect(center=(WIDTH // 2, 520))

        screen.blit(score_final, score_final_rect)
        mouse_pos = pygame.mouse.get_pos()
        # Retry

        if retry_rect.collidepoint(mouse_pos):
            screen.blit(retry_hover_surf, retry_rect)
        else:
            screen.blit(retry_surf, retry_rect)
        # backtomenu
        if backtomenu_rect.collidepoint(mouse_pos):
            screen.blit(backtomenu_hover_surf, backtomenu_rect)
        else:
            screen.blit(backtomenu_surf, backtomenu_rect)

        pygame.draw.polygon(
            screen,
            ROSE,
            [
                (WIDTH // 2 - 215, 610 - 8),
                (WIDTH // 2 - 215 + 6, 610),
                (WIDTH // 2 - 215, 610 + 8),
                (WIDTH // 2 - 215 - 6, 610),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 + 215, 610 - 8),
                (WIDTH // 2 + 215 + 6, 610),
                (WIDTH // 2 + 215, 610 + 8),
                (WIDTH // 2 + 215 - 6, 610),
            ],
        )
        screen.blit(instructions_surf, instructions_rect)
    # ----------------------Endgame transition screen----------------------
    elif game_state == "endgametrans":
        endgame_animation.update()
        endgame_animation.draw(screen)

        if not endgameanimation.is_animating:
            FLOOR = 941 - 175
            panda.sprite.rect.bottom = FLOOR
            game_state = "endgame"
    # ----------------------Endgame screen----------------------
    elif game_state == "endgame":
        if not pygame.mixer.get_busy():
            endgame_music.play(loops=-1)
        screen.blit(endgame_surf, (0, 0))
        particle_group.update()
        particle_group.draw(screen)

        time_passed = score - 66

        if time_passed <= 3:
            screen.blit(endgame_text_surf, endgame_text_rect)
        elif time_passed <= 6:
            if (pygame.time.get_ticks() // 200) % 2 == 0:
                screen.blit(endgame_text_surf, endgame_text_rect)
            else:
                screen.blit(endgame_text_surf1, endgame_text_rect2)
        # Player update and draw
        panda.update()
        panda.draw(screen)

        # Enemy update and draw
        enemy_group.update()
        enemy_group.draw(screen)

        score = display_score()
        if game_state in "endgame" and sprite_collisions():
            death_music.play()
            enddeathanimation.animate()
            game_state = "enddying"
    # ----------------------Endgame dying animation screen----------------------
    elif game_state == "enddying":
        endgame_music.fadeout(500)
        enddeath_animation.update()
        enddeath_animation.draw(screen)

        if not enddeathanimation.is_animating:
            game_state = "endgame death"
    # ----------------------Enddeath screen----------------------
    elif game_state == "endgame death":
        screen.blit(endgamedeath_surf, (0, 0))
        screen.blit(dead_surf, dead_rect)
        pygame.draw.line(
            screen, MUTED_PURPLE, (WIDTH // 2 - 60, 430), (WIDTH // 2 - 160, 430)
        )
        pygame.draw.line(
            screen, MUTED_PURPLE, (WIDTH // 2 + 60, 430), (WIDTH // 2 + 160, 430)
        )
        # Copied from Gemini 1.5 Pro to make a diamond
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2, 430 - 8),
                (WIDTH // 2 + 6, 430),
                (WIDTH // 2, 430 + 8),
                (WIDTH // 2 - 6, 430),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 - 30, 430 - 5),
                (WIDTH // 2 - 30 + 4, 430),
                (WIDTH // 2 - 30, 430 + 5),
                (WIDTH // 2 - 30 - 4, 430),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 + 30, 430 - 5),
                (WIDTH // 2 + 30 + 4, 430),
                (WIDTH // 2 + 30, 430 + 5),
                (WIDTH // 2 + 30 - 4, 430),
            ],
        )

        screen.blit(delement1_surf, delement1_rect)
        score_final = score_display_font.render(f"{score}", False, SOFT_LAVENDER)
        score_final_rect = score_final.get_rect(center=(WIDTH // 2, 520))

        screen.blit(score_final, score_final_rect)
        mouse_pos = pygame.mouse.get_pos()
        # Retry

        if retry_rect.collidepoint(mouse_pos):
            screen.blit(retry_hover_surf, retry_rect)
        else:
            screen.blit(retry_surf, retry_rect)
        # backtomenu
        if backtomenu_rect.collidepoint(mouse_pos):
            screen.blit(backtomenu_hover_surf, backtomenu_rect)
        else:
            screen.blit(backtomenu_surf, backtomenu_rect)

        pygame.draw.polygon(
            screen,
            ROSE,
            [
                (WIDTH // 2 - 215, 610 - 8),
                (WIDTH // 2 - 215 + 6, 610),
                (WIDTH // 2 - 215, 610 + 8),
                (WIDTH // 2 - 215 - 6, 610),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 + 215, 610 - 8),
                (WIDTH // 2 + 215 + 6, 610),
                (WIDTH // 2 + 215, 610 + 8),
                (WIDTH // 2 + 215 - 6, 610),
            ],
        )
        screen.blit(instructions_surf, instructions_rect)
    # ----------------------Victory transition screen----------------------
    elif game_state == "victorytrans":
        victorygame_animation.update()
        victorygame_animation.draw(screen)

        if not victorygameanimation.is_animating:
            FLOOR = 941 - 207
            panda.sprite.rect.bottom = FLOOR
            game_state = "victorygame"
    # ----------------------Victorygame screen----------------------
    elif game_state == "victorygame":
        if not pygame.mixer.get_busy():
            victory_music.play(loops=-1)
        screen.blit(victorygame_surf, (0, 0))
        particle_group.update()
        particle_group.draw(screen)

        time_passed = score - 103

        if time_passed <= 3:
            screen.blit(victorygame_text_surf, victorygame_text_rect)
        elif time_passed <= 6:
            if (pygame.time.get_ticks() // 200) % 2 == 0:
                screen.blit(victorygame_text_surf, victorygame_text_rect)
            else:
                screen.blit(victorygame_text_surf1, victorygame_text_rect2)

        # Player update and draw
        # Player update and draw
        panda.update()
        panda.draw(screen)

        # Enemy update and draw
        enemy_group.update()
        enemy_group.draw(screen)

        score = display_score()
        if game_state in "victorygame" and sprite_collisions():
            death_music.play()
            victorydeathanimation.animate()
            game_state = "victorydying"
    # ----------------------Victorygame dying animation screen----------------------
    elif game_state == "victorydying":
        victory_music.fadeout(500)
        victorydeath_animation.update()
        victorydeath_animation.draw(screen)

        if not victorydeathanimation.is_animating:
            game_state = "victorygame death"
    # ----------------------Victorydeath screen----------------------
    elif game_state == "victorygame death":
        screen.blit(victorygamedeath_surf, (0, 0))
        screen.blit(dead_surf, dead_rect)
        pygame.draw.line(
            screen, MUTED_PURPLE, (WIDTH // 2 - 60, 430), (WIDTH // 2 - 160, 430)
        )
        pygame.draw.line(
            screen, MUTED_PURPLE, (WIDTH // 2 + 60, 430), (WIDTH // 2 + 160, 430)
        )
        # Copied from Gemini 1.5 Pro to make a diamond
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2, 430 - 8),
                (WIDTH // 2 + 6, 430),
                (WIDTH // 2, 430 + 8),
                (WIDTH // 2 - 6, 430),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 - 30, 430 - 5),
                (WIDTH // 2 - 30 + 4, 430),
                (WIDTH // 2 - 30, 430 + 5),
                (WIDTH // 2 - 30 - 4, 430),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 + 30, 430 - 5),
                (WIDTH // 2 + 30 + 4, 430),
                (WIDTH // 2 + 30, 430 + 5),
                (WIDTH // 2 + 30 - 4, 430),
            ],
        )

        screen.blit(delement1_surf, delement1_rect)
        score_final = score_display_font.render(f"{score}", False, SOFT_LAVENDER)
        score_final_rect = score_final.get_rect(center=(WIDTH // 2, 520))

        screen.blit(score_final, score_final_rect)
        mouse_pos = pygame.mouse.get_pos()
        # Retry

        if retry_rect.collidepoint(mouse_pos):
            screen.blit(retry_hover_surf, retry_rect)
        else:
            screen.blit(retry_surf, retry_rect)
        # backtomenu
        if backtomenu_rect.collidepoint(mouse_pos):
            screen.blit(backtomenu_hover_surf, backtomenu_rect)
        else:
            screen.blit(backtomenu_surf, backtomenu_rect)

        pygame.draw.polygon(
            screen,
            ROSE,
            [
                (WIDTH // 2 - 215, 610 - 8),
                (WIDTH // 2 - 215 + 6, 610),
                (WIDTH // 2 - 215, 610 + 8),
                (WIDTH // 2 - 215 - 6, 610),
            ],
        )
        pygame.draw.polygon(
            screen,
            MUTED_PURPLE,
            [
                (WIDTH // 2 + 215, 610 - 8),
                (WIDTH // 2 + 215 + 6, 610),
                (WIDTH // 2 + 215, 610 + 8),
                (WIDTH // 2 + 215 - 6, 610),
            ],
        )
        screen.blit(instructions_surf, instructions_rect)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
