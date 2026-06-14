import pygame
import random
import math
import sys

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
FPS = 60
WHITE      = (255, 255, 255)
BLACK      = (0,   0,   0)
PY_BLUE    = (55,  118, 171)
PY_YELLOW  = (255, 212, 59)
RED        = (220, 50,  50)
GREEN      = (50,  200, 100)
ORANGE     = (255, 140, 0)
PURPLE     = (120, 60,  180)
BG_COLOR   = (15,  20,  40)
GRAY       = (100, 100, 120)
CYAN       = (80,  220, 220)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CODE SURVIVOR 🐍")
clock = pygame.time.Clock()

font_title  = pygame.font.SysFont("Consolas", 52, bold=True)
font_large  = pygame.font.SysFont("Consolas", 36, bold=True)
font_medium = pygame.font.SysFont("Consolas", 26, bold=True)
font_normal = pygame.font.SysFont("Consolas", 20)
font_small  = pygame.font.SysFont("Consolas", 15)
font_f      = pygame.font.SysFont("Consolas", 28, bold=True)

def draw_python_logo(surf, x, y, scale=1.0):
    s = scale

    pts_blue = [
        (x + int(10*s), y),
        (x + int(70*s), y),
        (x + int(90*s), y + int(20*s)),
        (x + int(90*s), y + int(55*s)),
        (x + int(10*s), y + int(55*s)),
    ]
    pygame.draw.polygon(surf, PY_BLUE, pts_blue)
    pygame.draw.rect(surf, PY_BLUE,
                     (x + int(-8*s), y + int(30*s), int(18*s), int(18*s)))
    pygame.draw.rect(surf, BLACK,
                     (x + int(-8*s), y + int(30*s), int(18*s), int(18*s)), 2)

    pts_yellow = [
        (x + int(10*s), y + int(55*s)),
        (x + int(90*s), y + int(55*s)),
        (x + int(90*s), y + int(95*s)),
        (x + int(75*s), y + int(110*s)),
        (x + int(10*s), y + int(110*s)),
    ]
    pygame.draw.polygon(surf, PY_YELLOW, pts_yellow)

    pts_connector = [
        (x + int(35*s), y + int(110*s)),
        (x + int(55*s), y + int(110*s)),
        (x + int(55*s), y + int(130*s)),
        (x + int(70*s), y + int(130*s)),
        (x + int(70*s), y + int(140*s)),
        (x + int(35*s), y + int(140*s)),
    ]
    pygame.draw.polygon(surf, PY_YELLOW, pts_connector)
    pygame.draw.polygon(surf, BLACK, pts_blue, 3)
    pygame.draw.polygon(surf, BLACK, pts_yellow, 3)
    pygame.draw.polygon(surf, BLACK, pts_connector, 3)
    pygame.draw.rect(surf, (200, 225, 245),
                     (x + int(20*s), y + int(8*s), int(55*s), int(38*s)))
    pygame.draw.rect(surf, (30, 60, 110),
                     (x + int(20*s), y + int(8*s), int(55*s), int(38*s)), 2)
    pygame.draw.rect(surf, BLACK,
                     (x + int(20*s), y + int(68*s), int(50*s), int(8*s)), 3)
    cx = x + int(45*s)
    cy = y + int(120*s)
    pygame.draw.circle(surf, PY_BLUE,   (cx - int(5*s), cy - int(4*s)), int(6*s))
    pygame.draw.circle(surf, PY_YELLOW, (cx + int(5*s), cy + int(4*s)), int(6*s))
    pygame.draw.circle(surf, BLACK,     (cx - int(5*s), cy - int(4*s)), int(6*s), 2)
    pygame.draw.circle(surf, BLACK,     (cx + int(5*s), cy + int(4*s)), int(6*s), 2)
    pygame.draw.circle(surf, WHITE, (cx - int(3*s), cy - int(6*s)), int(2*s))
    pygame.draw.circle(surf, WHITE, (cx + int(7*s), cy + int(2*s)), int(2*s))

def draw_student(surf, x, y):
    pygame.draw.rect(surf, (80, 130, 200), (x - 15, y - 10, 30, 35))
    pygame.draw.circle(surf, (255, 210, 170), (x, y - 22), 16)
    pygame.draw.ellipse(surf, (60, 40, 20), (x - 16, y - 38, 32, 20))
    pygame.draw.circle(surf, BLACK, (x - 5, y - 22), 3)
    pygame.draw.circle(surf, BLACK, (x + 5, y - 22), 3)
    pygame.draw.circle(surf, WHITE, (x - 4, y - 23), 1)
    pygame.draw.circle(surf, WHITE, (x + 6, y - 23), 1)
    pygame.draw.rect(surf, (40, 40, 50),  (x - 18, y + 5,  36, 20))
    pygame.draw.rect(surf, (80, 200, 220),(x - 16, y + 7,  32, 15))
    pygame.draw.rect(surf, (20, 20, 25),  (x - 20, y + 24, 40, 4))
    pygame.draw.rect(surf, (60, 100, 160), (x - 14, y + 25, 12, 20))
    pygame.draw.rect(surf, (60, 100, 160), (x + 2,  y + 25, 12, 20))
    pygame.draw.rect(surf, (30, 30, 30), (x - 16, y + 42, 14, 7))
    pygame.draw.rect(surf, (30, 30, 30), (x + 2,  y + 42, 14, 7))

def draw_exam(surf, x, y, type=0):
    type_colors = [
        ((240, 60, 60),  (200, 30, 30)),
        ((255, 120, 0),  (200, 80, 0)),
        ((180, 0, 200),  (130, 0, 150)),
        ((0, 160, 80),   (0, 120, 60)),
    ]
    base_col, border_col = type_colors[type % len(type_colors)]
    pts = [(x-16, y-20), (x+12, y-20), (x+20, y-12), (x+20, y+20), (x-16, y+20)]
    pygame.draw.polygon(surf, base_col, pts)
    pygame.draw.polygon(surf, border_col, pts, 2)
    pygame.draw.polygon(surf, border_col,
                        [(x+12, y-20), (x+20, y-12), (x+12, y-12)])
    txt = font_f.render("F", True, WHITE)
    surf.blit(txt, (x - txt.get_width()//2 - 2, y - txt.get_height()//2 + 2))
    for ly in [y + 10, y + 15]:
        pygame.draw.line(surf, (255, 200, 200), (x - 12, ly), (x + 14, ly), 1)

def draw_powerup(surf, x, y, type):
    if type == "coffee":
        pygame.draw.rect(surf, (160, 100, 60), (x-12, y-8, 24, 20))
        pygame.draw.arc(surf, (160, 100, 60), (x+10, y-2, 10, 14), -1.5, 1.5, 3)
        pygame.draw.rect(surf, (80, 50, 20), (x-12, y-8, 24, 5))
        for i in range(3):
            pygame.draw.arc(surf, WHITE,
                            (x - 8 + i*7, y - 20, 8, 12), 0, math.pi, 2)
        txt = font_small.render("☕", True, WHITE)
        surf.blit(txt, (x - 8, y + 14))

    elif type == "book":
        pygame.draw.rect(surf, PY_BLUE,      (x-14, y-16, 28, 34))
        pygame.draw.rect(surf, (30, 60, 120), (x-14, y-16,  4, 34))
        pygame.draw.line(surf, WHITE, (x-6, y-8), (x+10, y-8), 2)
        pygame.draw.line(surf, WHITE, (x-6, y-1), (x+10, y-1), 2)
        pygame.draw.line(surf, WHITE, (x-6, y+6), (x+6,  y+6), 2)
        txt = font_small.render("+50", True, PY_YELLOW)
        surf.blit(txt, (x - txt.get_width()//2, y + 20))

    elif type == "code":
        pygame.draw.rect(surf, (20, 40, 30), (x-16, y-14, 32, 28))
        pygame.draw.rect(surf, GREEN,        (x-16, y-14, 32, 28), 2)
        c = font_small.render("</> OK", True, GREEN)
        surf.blit(c, (x - c.get_width()//2, y - 7))

    elif type == "time":
        pygame.draw.circle(surf, (200, 200, 80), (x, y), 14)
        pygame.draw.circle(surf, (80, 80, 20),   (x, y), 14, 2)
        pygame.draw.line(surf, BLACK, (x, y), (x, y - 8), 2)
        pygame.draw.line(surf, BLACK, (x, y), (x + 6, y + 3), 2)
        txt = font_small.render("⏰", True, BLACK)
        surf.blit(txt, (x - 8, y + 16))

class Player:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT - 100
        self.speed = 5
        self.lives = 3
        self.invincible = 0
        self.coffee_boost = 0
        self.controls_reversed = 0
        self.width = 36
        self.height = 50

    def move(self, keys):
        dx = dy = 0
        if keys[pygame.K_LEFT]  or keys[pygame.K_a]: dx = -1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: dx =  1
        if keys[pygame.K_UP]    or keys[pygame.K_w]: dy = -1
        if keys[pygame.K_DOWN]  or keys[pygame.K_s]: dy =  1

        if self.controls_reversed > 0:
            dx, dy = -dx, -dy
            self.controls_reversed -= 1

        vel = self.speed + (3 if self.coffee_boost > 0 else 0)
        if self.coffee_boost > 0:
            self.coffee_boost -= 1

        self.x = max(self.width//2, min(WIDTH - self.width//2, self.x + dx * vel))
        self.y = max(60, min(HEIGHT - self.height, self.y + dy * vel))

    def take_damage(self):
        if self.invincible <= 0:
            self.lives -= 1
            self.invincible = 120
            return True
        return False

    def update(self):
        if self.invincible > 0:
            self.invincible -= 1

    def rect(self):
        return pygame.Rect(self.x - self.width//2, self.y - self.height//2,
                           self.width, self.height)

    def draw(self, surf):
        if self.invincible > 0 and self.invincible % 10 < 5:
            return
        draw_student(surf, self.x, self.y)
        if self.coffee_boost > 0:
            pygame.draw.circle(surf, ORANGE, (self.x, self.y - 45), 6)

class Exam:
    TYPES = {
        0: {"name": "Normal",       "vel": 3,   "avoid_pts": 10,  "scale": 1.0},
        1: {"name": "Surprise",     "vel": 5,   "avoid_pts": 20,  "scale": 1.3},
        2: {"name": "Final Project","vel": 2.5, "avoid_pts": 30,  "scale": 1.6},
        3: {"name": "Buggy Code",   "vel": 4,   "avoid_pts": 15,  "scale": 1.1},
    }

    def __init__(self, level=1):
        self.type = self._pick_type(level)
        info = self.TYPES[self.type]
        self.x = random.randint(40, WIDTH - 40)
        self.y = -30
        self.vel = info["vel"] + random.uniform(-0.5, 0.5) + (level - 1) * 0.4
        self.scale = info["scale"]
        self.avoided = False
        self.width  = int(36 * self.scale)
        self.height = int(40 * self.scale)
        self.angle  = random.uniform(-20, 20)
        self.spin   = random.uniform(-1, 1)

    def _pick_type(self, level):
        if level >= 3:
            return random.choices([0, 1, 2, 3], weights=[40, 25, 20, 15])[0]
        elif level == 2:
            return random.choices([0, 1, 3], weights=[60, 25, 15])[0]
        return 0

    def update(self, slow=False):
        vel = self.vel * (0.5 if slow else 1.0)
        self.y += vel
        self.angle += self.spin

    def rect(self):
        return pygame.Rect(self.x - self.width//2, self.y - self.height//2,
                           self.width, self.height)

    def draw(self, surf):
        tmp = pygame.Surface((60, 60), pygame.SRCALPHA)
        draw_exam(tmp, 30, 30, self.type)
        rot = pygame.transform.rotozoom(tmp, self.angle, self.scale)
        surf.blit(rot, (self.x - rot.get_width()//2,
                        self.y - rot.get_height()//2))

class PowerUp:
    TYPES = ["coffee", "book", "code", "time"]
    EFFECTS = {
        "coffee": "Speed Boost!",
        "book":   "+50 Points",
        "code":   "Bug Fixed!",
        "time":   "Slow Motion!",
    }

    def __init__(self):
        self.type = random.choice(self.TYPES)
        self.x = random.randint(30, WIDTH - 30)
        self.y = -20
        self.vel = random.uniform(1.5, 2.5)
        self.width  = 30
        self.height = 30
        self.glow = 0
        self.glow_dir = 1

    def update(self):
        self.y += self.vel
        self.glow = (self.glow + 3 * self.glow_dir) % 60
        if self.glow >= 60 or self.glow <= 0:
            self.glow_dir *= -1

    def rect(self):
        return pygame.Rect(self.x - self.width//2, self.y - self.height//2,
                           self.width, self.height)

    def draw(self, surf):
        pygame.draw.circle(surf, (255, 255, 100), (self.x, self.y), 22,
                           max(1, 3 - self.glow // 25))
        draw_powerup(surf, self.x, self.y, self.type)


class Notification:
    def __init__(self, text, x, y, color=WHITE):
        self.text  = text
        self.x     = x
        self.y     = y
        self.color = color
        self.life  = 90   # frames

    def update(self):
        self.y -= 0.8
        self.life -= 1

    def draw(self, surf):
        txt = font_medium.render(self.text, True, self.color)
        surf.blit(txt, (self.x - txt.get_width()//2, int(self.y)))


class PythonLauncher:
    def __init__(self):
        self.x     = WIDTH // 2
        self.y     = 30
        self.vel_x = 2
        self.scale = 0.85
        self.frame = 0

    def update(self):
        self.x += self.vel_x
        if self.x > WIDTH - 80 or self.x < 80:
            self.vel_x *= -1
        self.frame += 1

    def draw(self, surf):
        pygame.draw.ellipse(surf, (0, 0, 0),
                            (self.x - 45, self.y + 110, 90, 15))
        draw_python_logo(surf,
                         self.x - int(45 * self.scale),
                         self.y,
                         self.scale)
        if self.frame % 120 < 60:
            txt = font_small.render("FAILED!", True, RED)
            surf.blit(txt, (self.x - txt.get_width()//2, self.y - 18))

class Game:
    def __init__(self):
        self.reset()
        self.state = "menu"
        self.bg_stars = [(random.randint(0, WIDTH),
                          random.randint(0, HEIGHT),
                          random.uniform(0.5, 2.5))
                         for _ in range(80)]
        self.bg_offset = 0

    def reset(self):
        self.player       = Player()
        self.exams        = []
        self.powerups     = []
        self.notifications= []
        self.launcher     = PythonLauncher()
        self.score        = 0
        self.level        = 1
        self.slow_time    = 0
        self.exam_timer   = 0
        self.powerup_timer= 0
        self.survive_timer= 0
        self.frame        = 0
        self.exam_interval= 90

    def spawn_exam(self):
        self.exams.append(Exam(self.level))

    def spawn_powerup(self):
        self.powerups.append(PowerUp())

    def update_level(self):
        if self.score >= 1500 and self.level < 3:
            self.level = 3
            self.exam_interval = 45
        elif self.score >= 600 and self.level < 2:
            self.level = 2
            self.exam_interval = 65
            self.notifications.append(
                Notification("LEVEL 2!", WIDTH//2, HEIGHT//2, PY_YELLOW))

    def check_collisions(self):
        player_rect = self.player.rect()

        for ex in self.exams[:]:
            if player_rect.colliderect(ex.rect()):
                hit = self.player.take_damage()
                if hit:
                    self.notifications.append(
                        Notification("Failed Exam! -1❤️",
                                     self.player.x, self.player.y - 60, RED))
                    if ex.type == 3:   # Buggy Code: reverse controls
                        self.player.controls_reversed = 180
                        self.notifications.append(
                            Notification("Controls Reversed!",
                                         self.player.x, self.player.y - 90, PURPLE))
                        self.score = max(0, self.score - 30)
                    self.exams.remove(ex)

        for pu in self.powerups[:]:
            if player_rect.colliderect(pu.rect()):
                self.apply_powerup(pu)
                self.powerups.remove(pu)

    def apply_powerup(self, pu):
        name = pu.type
        if name == "coffee":
            self.player.coffee_boost = 240
            self.score += 10
            self.notifications.append(
                Notification("☕ Speed Boost!", self.player.x, self.player.y - 60, ORANGE))

        elif name == "book":
            self.score += 50
            self.notifications.append(
                Notification("📚 +50 Knowledge", self.player.x, self.player.y - 60, CYAN))

        elif name == "code":
            if self.exams:
                closest = min(self.exams,
                              key=lambda e: abs(e.x - self.player.x) + abs(e.y - self.player.y))
                self.exams.remove(closest)
                self.score += 75
                self.notifications.append(
                    Notification("💻 Bug Fixed! +75", self.player.x, self.player.y - 60, GREEN))
            else:
                self.score += 30
                self.notifications.append(
                    Notification("💻 +30 pts", self.player.x, self.player.y - 60, GREEN))

        elif name == "time":
            self.slow_time = 300
            self.score += 10
            self.notifications.append(
                Notification("⏰ Slow Motion!", self.player.x, self.player.y - 60, PY_YELLOW))

    def update(self, keys):
        self.frame += 1
        self.player.move(keys)
        self.player.update()
        self.launcher.update()

        if self.slow_time > 0:
            self.slow_time -= 1
        slow = self.slow_time > 0

        self.exam_timer += 1
        if self.exam_timer >= self.exam_interval:
            self.spawn_exam()
            self.exam_timer = 0
            if self.level == 3 and random.random() < 0.35:
                self.spawn_exam()

        self.powerup_timer += 1
        if self.powerup_timer >= 300:
            self.spawn_powerup()
            self.powerup_timer = 0

        for ex in self.exams[:]:
            ex.update(slow)
            if ex.y > HEIGHT + 40:
                if not ex.avoided:
                    self.score += 10
                    ex.avoided = True
                self.exams.remove(ex)

        for pu in self.powerups[:]:
            pu.update()
            if pu.y > HEIGHT + 40:
                self.powerups.remove(pu)

        self.survive_timer += 1
        if self.survive_timer >= 600:
            self.score += 100
            self.survive_timer = 0
            self.notifications.append(
                Notification("+100 Survived!", WIDTH//2, 200, GREEN))

        for n in self.notifications[:]:
            n.update()
            if n.life <= 0:
                self.notifications.remove(n)

        self.check_collisions()
        self.update_level()

        if self.score >= 3000:
            self.state = "victory"

        if self.player.lives <= 0:
            self.state = "gameover"

    def draw_background(self):
        screen.fill(BG_COLOR)
        self.bg_offset = (self.bg_offset + 0.3) % HEIGHT
        for (sx, sy, sv) in self.bg_stars:
            ny = (sy + self.bg_offset * sv * 0.1) % HEIGHT
            c = int(80 + 80 * sv / 2.5)
            pygame.draw.circle(screen, (c, c, c + 40), (int(sx), int(ny)), int(sv))
        pygame.draw.line(screen, PY_BLUE, (0, 55), (WIDTH, 55), 2)

    def draw_hud(self):
        pygame.draw.rect(screen, (0,   0,   0), (0, 0, WIDTH, 55))
        pygame.draw.line(screen, PY_BLUE, (0, 55), (WIDTH, 55), 2)

        for i in range(self.player.lives):
            pygame.draw.polygon(screen, RED,
                                [(15 + i*28, 30),
                                 (22 + i*28, 18),
                                 (29 + i*28, 30),
                                 (29 + i*28, 42),
                                 (22 + i*28, 48),
                                 (15 + i*28, 42)])

        txt_score = font_medium.render(f"SCORE: {self.score}", True, PY_YELLOW)
        screen.blit(txt_score, (WIDTH//2 - txt_score.get_width()//2, 14))

        txt_level = font_medium.render(f"LEVEL {self.level}", True, CYAN)
        screen.blit(txt_level, (WIDTH - txt_level.get_width() - 15, 14))

        cy = 58
        if self.slow_time > 0:
            txt = font_small.render(f"⏰ SLOW {self.slow_time//60+1}s", True, PY_YELLOW)
            screen.blit(txt, (10, cy)); cy += 18
        if self.player.coffee_boost > 0:
            txt = font_small.render(f"☕ SPD+ {self.player.coffee_boost//60+1}s", True, ORANGE)
            screen.blit(txt, (10, cy)); cy += 18
        if self.player.controls_reversed > 0:
            txt = font_small.render("⚠ REVERSED", True, PURPLE)
            screen.blit(txt, (10, cy))

    def draw_game(self):
        self.draw_background()
        for pu in self.powerups:
            pu.draw(screen)
        for ex in self.exams:
            ex.draw(screen)
        self.launcher.draw(screen)
        self.player.draw(screen)
        for n in self.notifications:
            n.draw(screen)
        self.draw_hud()

def draw_button(surf, text, rect, hover=False, color=PY_BLUE):
    col = tuple(min(255, c + 40) for c in color) if hover else color
    pygame.draw.rect(surf, col, rect, border_radius=8)
    pygame.draw.rect(surf, WHITE, rect, 2, border_radius=8)
    txt = font_medium.render(text, True, WHITE )
    surf.blit(txt, (rect.centerx - txt.get_width()//2,
                    rect.centery - txt.get_height()//2))

def screen_menu(game, events):
    screen.fill((8, 12, 30))
    t = pygame.time.get_ticks() / 1000
    for i in range(0, WIDTH, 40):
        for j in range(0, HEIGHT, 40):
            c = int(20 + 10 * math.sin(t + i * 0.05 + j * 0.05))
            pygame.draw.circle(screen, (c, c, c + 20), (i, j), 1)
    sx = int(WIDTH//2 - 50 + 12 * math.sin(t * 0.8))
    draw_python_logo(screen, sx - 45, 60, 1.1)

    txt = font_title.render("CODE SURVIVOR", True, PY_YELLOW)
    shadow = font_title.render("CODE SURVIVOR", True, (60, 40, 0))
    screen.blit(shadow, (WIDTH//2 - txt.get_width()//2 + 3, 203))
    screen.blit(txt,    (WIDTH//2 - txt.get_width()//2, 200))

    sub = font_normal.render("💻  SAVE YOUR SEMESTER  💻", True, CYAN)
    screen.blit(sub, (WIDTH//2 - sub.get_width()//2, 258))

    menu_buttons = [
        pygame.Rect(WIDTH//2 - 120, 310, 240, 48),
        pygame.Rect(WIDTH//2 - 120, 375, 240, 48),
        pygame.Rect(WIDTH//2 - 120, 440, 240, 48),
    ]
    labels = ["   PLAY   ", "INSTRUCTIONS", "    QUIT    "]
    mouse = pygame.mouse.get_pos()

    for i, (btn, lbl) in enumerate(zip(menu_buttons, labels)):
        color = GREEN if i == 0 else (RED if i == 2 else PY_BLUE)
        draw_button(screen, lbl, btn, btn.collidepoint(mouse), color)

    for ev in events:
        if ev.type == pygame.MOUSEBUTTONDOWN:
            if menu_buttons[0].collidepoint(ev.pos):
                game.reset(); game.state = "playing"
            elif menu_buttons[1].collidepoint(ev.pos):
                game.state = "instructions"
            elif menu_buttons[2].collidepoint(ev.pos):
                pygame.quit(); sys.exit()
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_RETURN:
            game.reset(); game.state = "playing"

    v = font_small.render("v1.0  |  made with Pygame  🐍", True, GRAY)
    screen.blit(v, (WIDTH//2 - v.get_width()//2, HEIGHT - 25))

def screen_instructions(game, events):
    screen.fill((8, 12, 30))
    title = font_large.render("── INSTRUCTIONS ──", True, PY_YELLOW)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 20))

    lines = [
        ("CONTROLS",                                              CYAN),
        ("  WASD / Arrow Keys : Move the student",               WHITE),
        ("",                                                      WHITE),
        ("ENEMIES",                                               RED),
        ("  📄 Normal Exam     – takes 1 life",                  WHITE),
        ("  📄 Surprise Exam   – faster, +pts to dodge",         WHITE),
        ("  📄 Final Project   – big and slow, very dangerous!",  WHITE),
        ("  📄 Buggy Code      – reverses your controls",         WHITE),
        ("",                                                      WHITE),
        ("POWER-UPS",                                             GREEN),
        ("  ☕ Coffee  – speed boost for 4 sec",                  WHITE),
        ("  📚 Book    – +50 knowledge points",                   WHITE),
        ("  💻 Code    – removes the closest exam",               WHITE),
        ("  ⏰ Time    – slows down exams for 5 sec",             WHITE),
        ("",                                                      WHITE),
        ("OBJECTIVE",                                             PY_YELLOW),
        ("  Reach 3000 points to PASS the semester!",            WHITE),
        ("  Survive 10s → +100 pts | Dodge exam → +10 pts",     WHITE),
    ]

    y = 65
    for text, color in lines:
        t = font_small.render(text, True, color)
        screen.blit(t, (30, y))
        y += 22

    btn = pygame.Rect(WIDTH//2 - 100, HEIGHT - 60, 200, 44)
    mouse = pygame.mouse.get_pos()
    draw_button(screen, "← BACK", btn, btn.collidepoint(mouse))

    for ev in events:
        if ev.type == pygame.MOUSEBUTTONDOWN and btn.collidepoint(ev.pos):
            game.state = "menu"
        if ev.type == pygame.KEYDOWN and ev.key in (pygame.K_ESCAPE, pygame.K_RETURN):
            game.state = "menu"


def screen_gameover(game, events):
    screen.fill((0, 0, 0))

    cx, cy_icon = WIDTH // 2, HEIGHT // 2 - 110
    pygame.draw.circle(screen, (255, 255, 255), (cx, cy_icon), 34)
    pygame.draw.circle(screen, (140, 180, 220), (cx, cy_icon), 34, 3)
    font_i = pygame.font.SysFont("Georgia", 38, italic=True)
    txt_i = font_i.render("i", True, (140, 180, 220))
    screen.blit(txt_i, (cx - txt_i.get_width()//2, cy_icon - txt_i.get_height()//2))

    font_karel = pygame.font.SysFont("Arial", 22)
    msg = "Karel finished running but didn't solve the problem."
    txt_msg = font_karel.render(msg, True, (60, 60, 60))
    screen.blit(txt_msg, (WIDTH//2 - txt_msg.get_width()//2, HEIGHT//2 - 50))

    font_sub = pygame.font.SysFont("Arial", 16)
    sub = font_sub.render(f"Final score: {game.score}  |  Level: {game.level}",
                          True, (160, 160, 160))
    screen.blit(sub, (WIDTH//2 - sub.get_width()//2, HEIGHT//2 - 10))

    COLOR_KAREL = (110, 90, 200)
    COLOR_HOVER = (130, 110, 220)
    btn = pygame.Rect(WIDTH//2 - 75, HEIGHT//2 + 40, 150, 42)
    mouse = pygame.mouse.get_pos()
    col_btn = COLOR_HOVER if btn.collidepoint(mouse) else COLOR_KAREL
    pygame.draw.rect(screen, col_btn, btn, border_radius=10)
    font_btn = pygame.font.SysFont("Arial", 18, bold=True)
    txt_btn = font_btn.render("Keep it up!", True, WHITE)
    screen.blit(txt_btn, (btn.centerx - txt_btn.get_width()//2,
                           btn.centery - txt_btn.get_height()//2))

    btn2 = pygame.Rect(WIDTH//2 - 70, HEIGHT//2 + 100, 140, 32)
    col_btn2 = (200, 200, 200) if btn2.collidepoint(mouse) else (220, 220, 220)
    pygame.draw.rect(screen, col_btn2, btn2, border_radius=8)
    txt_btn2 = font_sub.render("Back to menu", True, (80, 80, 80))
    screen.blit(txt_btn2, (btn2.centerx - txt_btn2.get_width()//2,
                            btn2.centery - txt_btn2.get_height()//2))

    for ev in events:
        if ev.type == pygame.MOUSEBUTTONDOWN:
            if btn.collidepoint(ev.pos):
                game.reset(); game.state = "playing"
            elif btn2.collidepoint(ev.pos):
                game.state = "menu"
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_r:
                game.reset(); game.state = "playing"
            elif ev.key == pygame.K_ESCAPE:
                game.state = "menu"

def screen_victory(game, events):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    screen.blit(overlay, (0, 0))

    box = pygame.Rect(WIDTH//2 - 220, HEIGHT//2 - 170, 440, 340)
    pygame.draw.rect(screen, (10, 30, 10), box, border_radius=12)
    pygame.draw.rect(screen, GREEN, box, 3, border_radius=12)

    t1 = font_large.render("YOU PASSED! 🎉", True, GREEN)
    screen.blit(t1, (WIDTH//2 - t1.get_width()//2, HEIGHT//2 - 145))

    t2 = font_medium.render("Code complete.", True, CYAN)
    screen.blit(t2, (WIDTH//2 - t2.get_width()//2, HEIGHT//2 - 90))

    t3 = font_medium.render("Semester saved.", True, WHITE)
    screen.blit(t3, (WIDTH//2 - t3.get_width()//2, HEIGHT//2 - 50))

    grade = min(20, 10 + int(game.score / 300))
    t4 = font_large.render(f"Final grade: {grade}/20", True, PY_YELLOW)
    screen.blit(t4, (WIDTH//2 - t4.get_width()//2, HEIGHT//2))

    t5 = font_normal.render(f"Total score: {game.score}", True, GRAY)
    screen.blit(t5, (WIDTH//2 - t5.get_width()//2, HEIGHT//2 + 50))

    btn = pygame.Rect(WIDTH//2 - 120, HEIGHT//2 + 105, 240, 44)
    mouse = pygame.mouse.get_pos()
    draw_button(screen, "BACK TO MENU", btn, btn.collidepoint(mouse))

    for ev in events:
        if ev.type == pygame.MOUSEBUTTONDOWN and btn.collidepoint(ev.pos):
            game.state = "menu"
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
            game.state = "menu"

def main():
    game = Game()

    while True:
        events = pygame.event.get()
        for ev in events:
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
                if game.state == "playing":
                    game.state = "menu"

        keys = pygame.key.get_pressed()

        if game.state == "menu":
            screen_menu(game, events)

        elif game.state == "instructions":
            screen_instructions(game, events)

        elif game.state == "playing":
            game.update(keys)
            game.draw_game()

        elif game.state == "gameover":
            game.draw_game()
            screen_gameover(game, events)

        elif game.state == "victory":
            game.draw_game()
            screen_victory(game, events)

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()