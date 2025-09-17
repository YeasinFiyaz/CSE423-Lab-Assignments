from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import sys

width, height = 800, 600   #Screen and game Parameter
catcher_x, catcher_y = 375, 50
catcher_width, catcher_height = 50, 20
diamond_x, diamond_y = random.randint(100, 700), 600
diamond_size = 20
diamond_speed = 0.5
score = 0


is_game_over = False  # States of the Game
is_paused = False

restart_btn = (50, 550)
pause_btn = (375, 550)
exit_btn = (700, 550)

def draw_point(x, y):
    glBegin(GL_POINTS)
    glVertex2i(int(x), int(y))
    glEnd()

def midpoint_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x2 >= x1 else -1
    sy = 1 if y2 >= y1 else -1

    is_steep = dy > dx
    if is_steep:
        x1, y1 = y1, x1
        x2, y2 = y2, x2
        dx, dy = dy, dx
        sx, sy = sy, sx

    d = 2 * dy - dx
    x, y = x1, y1

    for _ in range(int(dx) + 1):
        if is_steep:
            draw_point(y, x)
        else:
            draw_point(x, y)
        if d > 0:
            y += sy
            d -= 2 * dx
        x += sx
        d += 2 * dy

def draw_diamond(x, y):
    glColor3f(random.random(), random.random(), random.random())
    midpoint_line(x, y, x + diamond_size // 2, y + diamond_size // 2)
    midpoint_line(x + diamond_size // 2, y + diamond_size // 2, x, y + diamond_size)
    midpoint_line(x, y + diamond_size, x - diamond_size // 2, y + diamond_size // 2)
    midpoint_line(x - diamond_size // 2, y + diamond_size // 2, x, y)

def draw_catcher():
    if is_game_over:
        glColor3f(1.0, 0.0, 0.0)
    else:
        glColor3f(1.0, 1.0, 1.0)
    x, y = catcher_x, catcher_y
    midpoint_line(x, y, x + catcher_width // 2, y + catcher_height)
    midpoint_line(x + catcher_width // 2, y + catcher_height, x + catcher_width, y)
    midpoint_line(x + catcher_width, y, x, y)
    midpoint_line(x, y, x + catcher_width, y)

def draw_buttons():
    glColor3f(0.0, 1.0, 1.0) # Restart
    x, y = restart_btn
    midpoint_line(x + 20, y, x, y + 10)
    midpoint_line(x + 20, y + 20, x, y + 10)
    midpoint_line(x + 20, y, x + 20, y + 20)

    glColor3f(1.0, 0.75, 0.0)  # Pause/Play
    x, y = pause_btn
    if is_paused:
        midpoint_line(x, y, x + 20, y + 10)
        midpoint_line(x, y + 20, x + 20, y + 10)
    else:
        midpoint_line(x, y, x, y + 20)
        midpoint_line(x + 10, y, x + 10, y + 20)

    glColor3f(1.0, 0.0, 0.0)   # Exit
    x, y = exit_btn
    midpoint_line(x, y, x + 20, y + 20)
    midpoint_line(x + 20, y, x, y + 20)

def check_collision():
    global catcher_x, catcher_y, diamond_x, diamond_y
    return (diamond_x < catcher_x + catcher_width and
            diamond_x + diamond_size > catcher_x and
            diamond_y < catcher_y + catcher_height and
            diamond_y + diamond_size > catcher_y)

def reset_game():
    global catcher_x, diamond_x, diamond_y, diamond_speed, score, is_game_over, is_paused
    catcher_x = 375
    diamond_x = random.randint(100, 700)
    diamond_y = 600
    diamond_speed = 0.5
    score = 0
    is_game_over = False
    is_paused = False
    print("Starting Over")

def display():
    global diamond_y, diamond_x, score, is_game_over, diamond_speed

    glClear(GL_COLOR_BUFFER_BIT)

    if not is_game_over and not is_paused:
        diamond_y -= diamond_speed
        if check_collision():
            score += 1
            diamond_y = 600
            diamond_x = random.randint(100, 700)
            diamond_speed += 0.1
            print("Score:", score)
        elif diamond_y < 0:
            is_game_over = True
            print("Game Over. Final Score:", score)

    draw_diamond(diamond_x, diamond_y)
    draw_catcher()
    draw_buttons()

    glFlush()

def special_keys(key, x, y):
    global catcher_x
    if is_game_over or is_paused:
        return
    if key == GLUT_KEY_LEFT:
        if catcher_x > 0:
            catcher_x -= 10
    elif key == GLUT_KEY_RIGHT:
        if catcher_x + catcher_width < width:
            catcher_x += 10
    glutPostRedisplay()

def mouse_click(button, state, x, y):
    global is_paused
    if state != GLUT_DOWN:
        return
    y = height - y

    if restart_btn[0] <= x <= restart_btn[0] + 30 and restart_btn[1] <= y <= restart_btn[1] + 30:
        reset_game()
    elif pause_btn[0] <= x <= pause_btn[0] + 30 and pause_btn[1] <= y <= pause_btn[1] + 30:
        is_paused = not is_paused
    elif exit_btn[0] <= x <= exit_btn[0] + 30 and exit_btn[1] <= y <= exit_btn[1] + 30:
        print("Goodbye. Final Score:", score)
        sys.exit()

def timer(v):
    glutPostRedisplay()
    glutTimerFunc(16, timer, 0)

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, width, 0, height)
    glPointSize(2)

def main():
    glutInit()
    glutInitWindowSize(width, height)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutCreateWindow(b"Catch the Diamonds!")
    init()
    glutDisplayFunc(display)
    glutSpecialFunc(special_keys)
    glutMouseFunc(mouse_click)
    glutTimerFunc(0, timer, 0)
    glutMainLoop()

main()