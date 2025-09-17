#Task 1


from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random
import sys

rain_speed = 0.05
rain_drop_count = 100
rain_drops = []
rain_angle = 0
skin_color = [0.0, 0.0, 0.0]

def create_raindrop():
    x = (random.random() - 0.5) * 2.0
    y = random.random()
    return [x, y]

def initialize_rain():
    global rain_drops
    rain_drops = [create_raindrop() for _ in range(rain_drop_count)]

def draw_house():  #drawing house
    glColor3f(1.0, 0.0, 0.0) #red base 
    glBegin(GL_QUADS)
    glVertex2f(-0.5, -0.5)
    glVertex2f(0.5, -0.5)
    glVertex2f(0.5, 0.5)
    glVertex2f(-0.5, 0.5)
    glEnd()

    glColor3f(0.6, 0.3, 0.0)  #brown roof
    glBegin(GL_TRIANGLES)
    glVertex2f(-0.5, 0.5)
    glVertex2f(0.0, 1.0)
    glVertex2f(0.5, 0.5)
    glEnd()

    glColor3f(0.0, 0.0, 0.0)
    glBegin(GL_LINES)
    glVertex2f(-0.5, -0.5)
    glVertex2f(-0.5, 0.5)
    glVertex2f(0.5, -0.5)
    glVertex2f(0.5, 0.5)
    glVertex2f(0.5, 0.5)
    glVertex2f(-0.5, 0.5)
    glVertex2f(-0.5, -0.5)
    glVertex2f(0.5, -0.5)
    glEnd()

    glColor3f(1.0, 1.0, 1.0) #white windows
    glBegin(GL_QUADS)
    glVertex2f(-0.35, 0.0)  #left window designing
    glVertex2f(-0.15, 0.0)
    glVertex2f(-0.15, 0.25)
    glVertex2f(-0.35, 0.25)
    glEnd()

    glBegin(GL_QUADS)          #right window designing
    glVertex2f(0.15, 0.0)  
    glVertex2f(0.35, 0.0)
    glVertex2f(0.35, 0.25)
    glVertex2f(0.15, 0.25)
    glEnd()

    glColor3f(0.0, 0.0, 0.0)  #black grills of window
    glBegin(GL_LINES)
    glVertex2f(-0.25, 0.0)
    glVertex2f(-0.25, 0.25)
    glVertex2f(0.25, 0.0)
    glVertex2f(0.25, 0.25)
    glEnd()

    glBegin(GL_LINES)
    glVertex2f(-0.35, 0.125)
    glVertex2f(-0.15, 0.125)
    glVertex2f(0.15, 0.125)
    glVertex2f(0.35, 0.125)
    glEnd()

    glColor3f(0.0, 0.0, 0.0)  #creating door
    glBegin(GL_QUADS)
    glVertex2f(-0.15, -0.5)
    glVertex2f(0.15, -0.5)
    glVertex2f(0.15, 0.0)
    glVertex2f(-0.15, 0.0)
    glEnd()

def draw_bushes():
    glColor3f(0.0, 1.0, 0.0)
    bush_positions = [
        (-0.7, -0.75),
        (0.5, -0.75),
        (-0.3, -0.75),
        (0.0, -0.75),
    ]

    for pos in bush_positions:
        x_pos, y_pos = pos
        glBegin(GL_TRIANGLES)
        glVertex2f(x_pos, y_pos)
        glVertex2f(x_pos + 0.3, y_pos + 0.3)
        glVertex2f(x_pos - 0.3, y_pos + 0.3)
        glEnd()

def draw_rain():
    global rain_drops, rain_angle
    glLineWidth(1)

    for drop in rain_drops:
        x_direction = math.sin(rain_angle)  #changing the rain angle
        y_direction = math.cos(rain_angle)

        x = drop[0] + x_direction * rain_speed
        y = drop[1] - y_direction * rain_speed

        if y < -1:
            y = 1.0
            x = (random.random() - 0.5) * 2.0

        glColor3fv((0.6, 0.6, 1.0))
        glBegin(GL_LINES)
        glVertex2f(x, y)
        glVertex2f(x, y - 0.05)
        glEnd()

        drop[0] = x
        drop[1] = y

def handle_keypress(key, x, y):
    global rain_angle, skin_color
    if key == b'\x1b':   #oressing the keys from keyboards
        glutLeaveMainLoop()
    elif key == b'\xe0\x74':
        rain_angle -= 0.1
    elif key == b'\xe0\x75':
        rain_angle += 0.1
    elif key == b'n':
        skin_color = [0.0, 0.0, 0.0]
        glClearColor(0.0, 0.0, 0.0, 1.0)
        glutPostRedisplay()
    elif key == b'd':
        skin_color = [1.0, 1.0, 1.0]
        glClearColor(1.0, 1.0, 1.0, 1.0)
        glutPostRedisplay()

def setup_display():
    glClearColor(skin_color[0], skin_color[1], skin_color[2], 1.0)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

def render_scene():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glColor3f(1.0, 1.0, 0.0)
    glBegin(GL_QUADS)
    glVertex2f(-1.0, -1.0)
    glVertex2f(1.0, -1.0)
    glVertex2f(1.0, -0.5)
    glVertex2f(-1.0, -0.5)
    glEnd()

    draw_bushes()
    draw_house()
    draw_rain()

    glutSwapBuffers()

def reshape(width, height):
    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1.0, 1.0, -1.0, 1.0)
    glMatrixMode(GL_MODELVIEW)

def main():
    global rain_angle, skin_color
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"House in Rain by Yeasin")

    initialize_rain()
    setup_display()

    glutDisplayFunc(render_scene)
    glutIdleFunc(render_scene)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(handle_keypress)

    glutMainLoop()

if __name__ == "__main__":
    main()












#Task 2



from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

width, height = 800, 600
points = []
is_frozen = False
speed_factor = 0.5
last_blink_time = time.time()

BACKGROUND_COLOR = (0, 0, 0)

class Point:
    def __init__(self, x, y, dx, dy, color):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.color = color
        self.is_blinking = False
        self.blink_color = (0, 0, 0)

def init():
    glClearColor(*BACKGROUND_COLOR, 1.0)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glPointSize(5)

def draw_point(x, y, color):
    glColor3f(color[0], color[1], color[2])
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()

def update_points():
    global points
    for point in points:
        if is_frozen:
            continue
        point.x += point.dx * speed_factor
        point.y += point.dy * speed_factor

        if point.x < -1 or point.x > 1:
            point.dx = -point.dx
        if point.y < -1 or point.y > 1:
            point.dy = -point.dy

        if point.is_blinking:
            current_time = time.time()
            if current_time - last_blink_time >= 1:
                if point.color == point.blink_color:
                    point.color = (random.random(), random.random(), random.random())
                else:
                    point.color = point.blink_color
                last_blink_time = current_time

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    update_points()
    for point in points:
        draw_point(point.x, point.y, point.color)
    glutSwapBuffers()

def right_click(x, y):
    color = (random.random(), random.random(), random.random())
    dx = 1
    dy = 1
    points.append(Point(x, y, dx, dy, color))

def left_click(x, y):
    global points
    for point in points:
        if point.x == x and point.y == y:
            point.is_blinking = not point.is_blinking
            point.blink_color = point.color if point.is_blinking else BACKGROUND_COLOR

def key_pressed(key, x, y):
    global is_frozen, speed_factor
    if key == b' ':
        is_frozen = not is_frozen
    elif key == b'\x1b':
        glutLeaveMainLoop()

def special_key_pressed(key, x, y):
    global speed_factor
    if key == GLUT_KEY_UP:
        speed_factor += 0.1
    elif key == GLUT_KEY_DOWN:
        speed_factor -= 0.1
        if speed_factor < 0.1:
            speed_factor = 0.1

def mouse_button(button, state, x, y):
    x = (x - width / 2) / (width / 2)
    y = -(y - height / 2) / (height / 2)

    if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        right_click(x, y)
    elif button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        left_click(x, y)

def init_glut():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(width, height)
    glutCreateWindow(b"Moving Points by Yeasin")

    init()
    glutDisplayFunc(display)
    glutIdleFunc(display)
    glutKeyboardFunc(key_pressed)
    glutSpecialFunc(special_key_pressed)
    glutMouseFunc(mouse_button)

    glutMainLoop()

if __name__ == "__main__":
    init_glut()
