import pygame
import sys
import random

pygame.init()

# الشاشة ملء الشاشة
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Baali Djelali بالنقاط الاحترافية")

clock = pygame.time.Clock()

# إعدادات النقاط
dot_size = 5
spacing = 10  # المسافة بين النقاط
colors = [(0, 255, 0), (0, 200, 0), (0, 150, 0)]  # تدرج أخضر
fall_speed_range = (2, 7)  # سرعة مختلفة لكل نقطة

# رسم كل حرف كنقاط
letters = {
    "A": [
        "  X  ",
        " X X ",
        "X   X",
        "XXXXX",
        "X   X",
        "X   X",
        "X   X"
    ],
    "B": [
        "XXXX ",
        "X   X",
        "X   X",
        "XXXX ",
        "X   X",
        "X   X",
        "XXXX "
    ],
    "D": [
        "XXXX ",
        "X   X",
        "X   X",
        "X   X",
        "X   X",
        "X   X",
        "XXXX "
    ],
    "E": [
        "XXXXX",
        "X    ",
        "X    ",
        "XXXX ",
        "X    ",
        "X    ",
        "XXXXX"
    ],
    "I": [
        "XXX",
        " X ",
        " X ",
        " X ",
        " X ",
        " X ",
        "XXX"
    ],
    "J": [
        "  XXX",
        "   X ",
        "   X ",
        "   X ",
        "X  X ",
        "X  X ",
        " XX  "
    ],
    "L": [
        "X    ",
        "X    ",
        "X    ",
        "X    ",
        "X    ",
        "X    ",
        "XXXXX"
    ],
    " ": [
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        "     "
    ]
}

# اسمك
name = "BAALI DJELALI"

# إعداد قائمة النقاط مع موقعها النهائي وسرعة ووميض
dots = []
x_offset = 50
y_offset = HEIGHT//3

for char in name:
    char = char.upper()
    pattern = letters.get(char, letters[" "])
    for row_idx, row in enumerate(pattern):
        for col_idx, c in enumerate(row):
            if c == "X":
                final_x = x_offset + col_idx * spacing
                final_y = y_offset + row_idx * spacing
                start_y = random.randint(-HEIGHT, -10)
                speed = random.randint(*fall_speed_range)
                color = random.choice(colors)
                dots.append([final_x, start_y, final_y, speed, color, False])  # False = وميض
    x_offset += (len(pattern[0]) + 1) * spacing

# اللعبة
running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    # رسم النقاط وسقوطها
    for dot in dots:
        final_y = dot[2]
        if dot[1] < final_y:
            dot[1] += dot[3]  # سرعة مختلفة لكل نقطة
            if dot[1] >= final_y:
                dot[1] = final_y
                dot[5] = True  # وميض عند اكتمال الموقع
        # وميض أخضر فاتح عند الاستقرار
        draw_color = (0, 255, 0) if not dot[5] else (0, 255, 150)
        pygame.draw.circle(screen, draw_color, (dot[0], int(dot[1])), dot_size)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()