import asyncio
import pygame
import random
import math

# ==========================================
# 1. CONFIGURACIÓN
# ==========================================

pygame.init()

WIDTH = 1100
HEIGHT = 800
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("DIGITAL GARDEN | Generative Art")

clock = pygame.time.Clock()

BLACK = (3, 4, 8)
WHITE = (245, 240, 245)

# Fuentes
font_small = pygame.font.SysFont("Courier", 12)
font_title = pygame.font.SysFont("Courier", 18)

# Fuentes para la dedicatoria
font_message = pygame.font.SysFont("georgia", 16, italic=True)
font_signature = pygame.font.SysFont("georgia", 14, italic=True)

# ==========================================
# 2. PALETA DE COLORES
# ==========================================

FLOWER_COLORS = [
    (235, 75, 125),
    (245, 125, 155),
    (175, 105, 220),
    (245, 185, 75),
    (220, 65, 95),
    (130, 155, 230),
    (245, 145, 190)
]

STEM_COLOR = (45, 105, 70)
LEAF_COLOR = (35, 125, 80)

# ==========================================
# 3. FUNCIONES MATEMÁTICAS
# ==========================================

def lerp(a, b, t):
    return a + (b - a) * t


def distance(x1, y1, x2, y2):
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)


# ==========================================
# 4. EFECTOS DE ILUMINACIÓN
# ==========================================

def draw_glow(surface, x, y, color, radius):

    glow = pygame.Surface(
        (radius * 2, radius * 2),
        pygame.SRCALPHA
    )

    for i in range(radius, 0, -3):

        alpha = int(3 + 15 * (1 - i / radius))

        pygame.draw.circle(
            glow,
            (*color, alpha),
            (radius, radius),
            i
        )

    surface.blit(
        glow,
        (int(x-radius), int(y-radius)),
        special_flags=pygame.BLEND_RGBA_ADD
    )


# ==========================================
# 5. CREACIÓN DE PÉTALOS
# ==========================================

def create_petal(color, width=45, height=85):

    surface = pygame.Surface(
        (width + 20, height + 20),
        pygame.SRCALPHA
    )

    rect = pygame.Rect(
        10, 10, width, height
    )

    pygame.draw.ellipse(
        surface,
        color,
        rect
    )

    light = tuple(
        min(255, int(c * 1.3))
        for c in color
    )

    pygame.draw.ellipse(
        surface,
        (*light, 100),
        (15, 15, width - 10, height - 15)
    )

    for _ in range(8):

        px = random.randint(15, width)
        py = random.randint(15, height)

        pygame.draw.circle(
            surface,
            (*light, 80),
            (px, py),
            1
        )

    return surface


# ==========================================
# 6. CLASE TULIPÁN
# ==========================================

class Tulip:

    def __init__(self, x, y, size, color):

        self.x = x
        self.y = y
        self.size = size
        self.color = color

        self.phase = random.uniform(0, math.pi * 2)
        self.rotation = random.uniform(-5, 5)

        self.width = 100
        self.height = 105

        self.flower = pygame.Surface(
            (self.width, self.height),
            pygame.SRCALPHA
        )

        self.create_flower()

    def create_flower(self):

        w = self.width
        h = self.height

        r, g, b = self.color

        points = [
            (w * 0.50, h * 0.96),
            (w * 0.29, h * 0.88),
            (w * 0.17, h * 0.68),
            (w * 0.12, h * 0.38),
            (w * 0.17, h * 0.16),
            (w * 0.27, h * 0.34),
            (w * 0.37, h * 0.08),
            (w * 0.49, h * 0.31),
            (w * 0.62, h * 0.06),
            (w * 0.72, h * 0.33),
            (w * 0.84, h * 0.15),
            (w * 0.88, h * 0.42),
            (w * 0.82, h * 0.72),
            (w * 0.70, h * 0.88)
        ]

        points = [
            (int(x), int(y))
            for x, y in points
        ]

        pygame.draw.polygon(
            self.flower,
            self.color,
            points
        )

        mask = pygame.mask.from_surface(self.flower)

        for py in range(5, h, 5):

            for px in range(5, w, 5):

                if mask.get_at((px, py)):

                    variation = random.randint(-35, 35)

                    pixel_color = (
                        max(0, min(255, r + variation)),
                        max(0, min(255, g + variation)),
                        max(0, min(255, b + variation))
                    )

                    pygame.draw.rect(
                        self.flower,
                        pixel_color,
                        (px, py, 4, 4)
                    )

        dark = (
            int(r * 0.55),
            int(g * 0.55),
            int(b * 0.55)
        )

        light = (
            min(255, int(r * 1.3)),
            min(255, int(g * 1.3)),
            min(255, int(b * 1.3))
        )

        pygame.draw.lines(
            self.flower,
            dark,
            False,
            [(28, 30), (37, 55), (48, 91)],
            3
        )

        pygame.draw.lines(
            self.flower,
            dark,
            False,
            [(72, 28), (64, 55), (51, 91)],
            3
        )

        pygame.draw.lines(
            self.flower,
            light,
            False,
            [(48, 12), (50, 40), (50, 75)],
            2
        )

        pygame.draw.ellipse(
            self.flower,
            dark,
            (28, 78, 45, 16)
        )

        for _ in range(35):

            px = random.randint(15, 85)
            py = random.randint(15, 85)

            if mask.get_at((px, py)):

                pygame.draw.rect(
                    self.flower,
                    light,
                    (px, py, 2, 2)
                )

    def draw(self, surface, time):

        sway = math.sin(
            time * 1.2 + self.phase
        ) * 4 * self.size

        rotated = pygame.transform.rotozoom(
            self.flower,
            self.rotation + sway,
            self.size
        )

        rect = rotated.get_rect(
            center=(
                int(self.x + sway),
                int(self.y)
            )
        )

        surface.blit(rotated, rect)


# ==========================================
# 7. CLASE HOJAS
# ==========================================

class Leaf:

    def __init__(self, x, y, direction, size):

        self.x = x
        self.y = y
        self.direction = direction
        self.size = size

    def draw(self, surface, time):

        sway = math.sin(time + self.x) * 5

        start = (self.x, self.y)

        tip = (
            self.x + self.direction * 75 * self.size + sway,
            self.y - 65 * self.size
        )

        middle = (
            self.x + self.direction * 35 * self.size + sway,
            self.y - 45 * self.size
        )

        points = [
            start,
            middle,
            (
                tip[0] + 15*self.size,
                tip[1] - 5*self.size
            ),
            tip,
            (
                middle[0] - 10*self.size,
                middle[1] + 12*self.size
            )
        ]

        points = [
            (int(x), int(y))
            for x, y in points
        ]

        pygame.draw.polygon(
            surface,
            LEAF_COLOR,
            points
        )

        pygame.draw.lines(
            surface,
            (100, 170, 105),
            False,
            [start, middle, tip],
            2
        )


# ==========================================
# 8. CLASE PARTÍCULAS
# ==========================================

class Particle:

    def __init__(self):
        self.reset()

    def reset(self):

        self.x = random.uniform(0, WIDTH)
        self.y = random.uniform(-HEIGHT, HEIGHT)

        self.speed = random.uniform(0.5, 2.5)
        self.size = random.randint(1, 3)
        self.sway = random.uniform(0.5, 2)
        self.phase = random.uniform(0, 6)

        self.color = random.choice([
            (255, 180, 205),
            (255, 220, 150),
            (180, 150, 255),
            (255, 255, 255)
        ])

    def update(self, time):

        self.y += self.speed

        self.x += math.sin(
            time + self.phase
        ) * self.sway

        if self.y > HEIGHT:
            self.reset()
            self.y = -10

    def draw(self, surface):

        pygame.draw.circle(
            surface,
            self.color,
            (int(self.x), int(self.y)),
            self.size
        )


# ==========================================
# 9. PÉTALOS QUE CAEN
# ==========================================

class FallingPetal:

    def __init__(self):
        self.reset()

    def reset(self):

        self.x = random.randint(0, WIDTH)
        self.y = random.randint(-HEIGHT, -20)

        self.speed = random.uniform(1, 3)
        self.rotation = random.uniform(0, 360)
        self.rotation_speed = random.uniform(-3, 3)
        self.size = random.uniform(0.3, 0.7)

        self.color = random.choice(FLOWER_COLORS)

    def update(self, time):

        self.y += self.speed

        self.x += math.sin(
            time * 1.5 + self.rotation
        ) * 1.2

        self.rotation += self.rotation_speed

        if self.y > HEIGHT + 30:
            self.reset()

    def draw(self, surface):

        petal = pygame.Surface(
            (30, 45),
            pygame.SRCALPHA
        )

        pygame.draw.ellipse(
            petal,
            (*self.color, 210),
            (3, 3, 24, 38)
        )

        rotated = pygame.transform.rotate(
            petal,
            self.rotation
        )

        rotated = pygame.transform.smoothscale(
            rotated,
            (
                max(1, int(rotated.get_width()*self.size)),
                max(1, int(rotated.get_height()*self.size))
            )
        )

        surface.blit(
            rotated,
            rotated.get_rect(
                center=(int(self.x), int(self.y))
            )
        )


# ==========================================
# 10. LLUVIA DIGITAL
# ==========================================

class Rain:

    def __init__(self):

        self.x = random.randint(0, WIDTH)
        self.y = random.randint(-HEIGHT, HEIGHT)

        self.speed = random.uniform(5, 9)
        self.length = random.randint(5, 15)

    def update(self):

        self.y += self.speed

        if self.y > HEIGHT:

            self.y = random.randint(-100, -10)
            self.x = random.randint(0, WIDTH)

    def draw(self, surface):

        pygame.draw.line(
            surface,
            (65, 75, 100),
            (int(self.x), int(self.y)),
            (int(self.x-2), int(self.y+self.length)),
            1
        )


# ==========================================
# 11. CONSTRUCCIÓN DEL RAMO
# ==========================================

tulips = [

    Tulip(350, 175, 0.90, (190, 175, 135)),
    Tulip(430, 145, 0.90, (220, 105, 145)),
    Tulip(510, 155, 1.00, (225, 175, 65)),
    Tulip(590, 195, 0.85, (145, 115, 180)),

    Tulip(285, 255, 0.95, (225, 175, 85)),
    Tulip(385, 260, 1.00, (145, 115, 185)),
    Tulip(485, 250, 1.00, (205, 195, 155)),
    Tulip(585, 275, 0.95, (225, 105, 75)),
    Tulip(680, 280, 0.85, (195, 100, 135)),

    Tulip(340, 365, 1.00, (210, 110, 75)),
    Tulip(450, 365, 1.05, (210, 105, 145)),
    Tulip(555, 370, 0.95, (230, 185, 65)),
    Tulip(650, 375, 0.90, (155, 155, 170)),

    Tulip(405, 460, 0.90, (150, 115, 195)),
    Tulip(525, 455, 0.95, (225, 180, 80))
]

leaves = [
    Leaf(450, 480, -1, 1.0),
    Leaf(470, 520, 1, 0.9),
    Leaf(520, 490, -1, 0.8),
    Leaf(540, 540, 1, 1.0),
    Leaf(420, 550, -1, 0.8),
    Leaf(490, 570, 1, 0.7)
]

particles = [Particle() for _ in range(100)]
falling_petals = [FallingPetal() for _ in range(30)]
rain = [Rain() for _ in range(65)]


# ==========================================
# 12. DIBUJAR LOS TALLOS
# ==========================================

def draw_stems(surface, time):

    for tulip in tulips:

        sway = math.sin(
            time * 1.2 + tulip.phase
        ) * 5 * tulip.size

        start = (
            int(tulip.x + sway),
            int(tulip.y + 25)
        )

        end = (
            500 + int((tulip.x-500)*0.18),
            630
        )

        pygame.draw.line(
            surface,
            STEM_COLOR,
            start,
            end,
            5
        )


# ==========================================
# 13. ENVOLTURA DEL RAMO
# ==========================================

def draw_wrapper(surface):

    wrapper = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    pygame.draw.polygon(
        wrapper,
        (48, 59, 58, 235),
        [
            (240, 445),
            (760, 445),
            (555, 750),
            (440, 750)
        ]
    )

    pygame.draw.polygon(
        wrapper,
        (25, 40, 38, 100),
        [
            (300, 470),
            (700, 470),
            (545, 735),
            (455, 735)
        ]
    )

    folds = [
        [(240, 445), (390, 600), (440, 750)],
        [(330, 445), (450, 620), (475, 750)],
        [(760, 445), (610, 600), (555, 750)],
        [(680, 445), (550, 620), (525, 750)]
    ]

    for fold in folds:

        pygame.draw.lines(
            wrapper,
            (125, 140, 130, 150),
            False,
            fold,
            2
        )

    pygame.draw.line(
        wrapper,
        (145, 150, 140, 180),
        (240, 445),
        (760, 445),
        3
    )

    pygame.draw.polygon(
        wrapper,
        (190, 95, 125, 255),
        [
            (445, 625),
            (555, 625),
            (535, 660),
            (465, 660)
        ]
    )

    pygame.draw.ellipse(
        wrapper,
        (210, 115, 145, 255),
        (400, 610, 65, 35)
    )

    pygame.draw.ellipse(
        wrapper,
        (210, 115, 145, 255),
        (535, 610, 65, 35)
    )

    pygame.draw.circle(
        wrapper,
        (235, 145, 170, 255),
        (500, 640),
        13
    )

    pygame.draw.polygon(
        wrapper,
        (170, 75, 110, 255),
        [
            (475, 650),
            (500, 655),
            (470, 720),
            (450, 700)
        ]
    )

    pygame.draw.polygon(
        wrapper,
        (170, 75, 110, 255),
        [
            (515, 650),
            (530, 650),
            (555, 715),
            (535, 725)
        ]
    )

    surface.blit(wrapper, (0, 0))


# ==========================================
# 14. DEDICATORIA PARA SOFI
# ==========================================

def draw_dedication(surface):

    message = "Sofi, dure 3 semanas haciendote estos tulipanes cada noche"
    message2 = "Este es mi proyecto más largo hasta ahora, TE AMO JEJEJEJE."
    signature = "— Kalany (pos quien más)"

    white = (205, 200, 210)
    pink = (225, 165, 185)
    muted = (105, 95, 115)

    # Esquina inferior derecha, fuera del ramo
    right = WIDTH - 35
    top = HEIGHT - 95

    line1 = font_message.render(message, True, white)
    line2 = font_message.render(message2, True, white)
    author = font_signature.render(signature, True, pink)

    surface.blit(line1, (right - line1.get_width(), top))
    surface.blit(line2, (right - line2.get_width(), top + 24))
    surface.blit(author, (right - author.get_width(), top + 53))

    # Línea decorativa discreta
    pygame.draw.line(
        surface,
        muted,
        (right - 190, top - 10),
        (right, top - 10),
        1
    )


# ==========================================
# 15. BUCLE PRINCIPAL
# ==========================================

async def main():
    running = True
    start_time = pygame.time.get_ticks()

    while running:

        clock.tick(FPS)

        time = (
            pygame.time.get_ticks() - start_time
        ) / 1000

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

        screen.fill(BLACK)

        # Lluvia
        for drop in rain:
            drop.update()
            drop.draw(screen)

        # Tallos
        draw_stems(screen, time)

        # Envoltura
        draw_wrapper(screen)

        # Hojas
        for leaf in leaves:
            leaf.draw(screen, time)

        # Flores
        for tulip in tulips:
            tulip.draw(screen, time)

        # Partículas
        for particle in particles:
            particle.update(time)
            particle.draw(screen)

        # Pétalos cayendo
        for petal in falling_petals:
            petal.update(time)
            petal.draw(screen)

        # Dedicatoria: se dibuja al final para que permanezca visible
        draw_dedication(screen)

        pygame.display.flip()
        await asyncio.sleep(0)


    pygame.quit()


asyncio.run(main())
