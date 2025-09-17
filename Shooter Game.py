from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import math


# Global Variables

camera_pos = (0, 500, 500)
fovY = 120
GRID_LENGTH = 600
player_angle = 0  # This controls the player's rotation (global)
player_pos = [0, 0, 0]

bullets = []
bullet_speed = 3

enemies = []
enemy_speed = 0.03  # Slower movement towards player

life = 5
missed_bullets = 0
game_over = False
cheat_mode = False  # Controls if cheat mode is active
cheat_vision = False
first_person = False
rand_var = 423

score = 0  # Track the score for each enemy hit

# For enemy "blip" animation
enemy_scale = []
scaling_dir = []


# Helper Functions


def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000, 0, 800)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def draw_player():
    glPushMatrix()
    glTranslatef(player_pos[0], player_pos[1], player_pos[2])

    # Base (cuboid legs)
    glPushMatrix()
    glColor3f(0.5, 0.5, 1)
    glScalef(1, 1, 0.5)
    glutSolidCube(50)
    glPopMatrix()

    # Body (cylinder)
    glPushMatrix()
    glColor3f(0, 1, 0)
    glTranslatef(0, 0, 30)
    glRotatef(-90, 1, 0, 0)
    gluCylinder(gluNewQuadric(), 15, 15, 60, 20, 20)
    glPopMatrix()

    # Head (sphere)
    glPushMatrix()
    glColor3f(1, 0.8, 0.6)
    glTranslatef(0, 0, 100)
    gluSphere(gluNewQuadric(), 20, 20, 20)
    glPopMatrix()

    # Gun (cylinder)
    glPushMatrix()
    glColor3f(1, 0, 0)
    glTranslatef(0, 20, 70)
    glRotatef(player_angle, 0, 0, 1)  # Gun rotates based on player_angle
    glRotatef(-90, 1, 0, 0)
    gluCylinder(gluNewQuadric(), 5, 5, 50, 20, 20)
    glPopMatrix()

    glPopMatrix()

def draw_enemy(x, y, z, scale):
    glPushMatrix()
    glTranslatef(x, y, z)
    glScalef(scale, scale, scale)

    # Big Sphere
    glColor3f(1, 0, 1)
    gluSphere(gluNewQuadric(), 25, 20, 20)

    # Small Sphere
    glTranslatef(0, 0, 30)
    glColor3f(0, 1, 1)
    gluSphere(gluNewQuadric(), 15, 20, 20)

    glPopMatrix()

def draw_bullet(x, y, z):
    glPushMatrix()
    glTranslatef(x, y, z)
    glColor3f(0, 0, 0)  # Bullet color changed to black
    glScalef(1, 1, 1)
    glutSolidCube(10)
    glPopMatrix()

def setupCamera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, 1.25, 0.1, 1500)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    x, y, z = camera_pos
    look_x, look_y, look_z = 0, 0, 0

    if first_person:
        look_x = player_pos[0] + 100 * math.cos(math.radians(player_angle))
        look_y = player_pos[1] + 100 * math.sin(math.radians(player_angle))
        look_z = player_pos[2] + 50
        gluLookAt(player_pos[0], player_pos[1], player_pos[2] + 50,
                  look_x, look_y, look_z,
                  0, 0, 1)
    else:
        gluLookAt(x, y, z, 0, 0, 0, 0, 0, 1)

def reset_game():
    global life, missed_bullets, game_over, score, bullets, enemies, enemy_scale, scaling_dir
    player_pos[0] = 0
    player_pos[1] = 0
    life = 5
    missed_bullets = 0
    score = 0  # Reset score
    game_over = False
    bullets = []
    enemies = []
    enemy_scale = []
    scaling_dir = []
    for _ in range(5):
        spawn_enemy()

def spawn_enemy():
    if len(enemies) < 5:  # Ensure that only 5 enemies are present at any time
        x = random.randint(-GRID_LENGTH // 2, GRID_LENGTH // 2)
        y = random.randint(-GRID_LENGTH // 2, GRID_LENGTH // 2)
        enemies.append([x, y, 0])
        enemy_scale.append(1.0)
        scaling_dir.append(1)

def move_enemies():
    global life, game_over
    for idx, enemy in enumerate(enemies):
        dx = player_pos[0] - enemy[0]
        dy = player_pos[1] - enemy[1]
        distance = math.sqrt(dx ** 2 + dy ** 2)

        if distance < 30:
            if not cheat_mode:  # If cheat mode is off, reduce life on enemy touch
                life -= 1
                if life <= 0:
                    game_over = True
            enemies.pop(idx)
            enemy_scale.pop(idx)
            scaling_dir.pop(idx)
            spawn_enemy()
            return

        if distance != 0:
            enemy[0] += (dx / distance) * enemy_speed
            enemy[1] += (dy / distance) * enemy_speed

def move_bullets():
    global missed_bullets, game_over, score
    to_remove = []
    for i, bullet in enumerate(bullets):
        bullet[0] += bullet_speed * math.cos(math.radians(bullet[3]))
        bullet[1] += bullet_speed * math.sin(math.radians(bullet[3]))

        # Check if bullet hits enemy
        hit_enemy = False
        for e_idx, enemy in enumerate(enemies):
            dist = math.sqrt((bullet[0] - enemy[0]) ** 2 + (bullet[1] - enemy[1]) ** 2)
            if dist < 30:  # Bullet hits enemy
                hit_enemy = True
                bullets.pop(i)
                enemies.pop(e_idx)
                enemy_scale.pop(e_idx)
                scaling_dir.pop(e_idx)
                spawn_enemy()  # Spawn a new enemy
                score += 10  # Increase score on hit
                break  # Exit the loop after hitting one enemy

        if hit_enemy:
            continue

        # Check if the bullet goes out of bounds (missed)
        if abs(bullet[0]) > GRID_LENGTH or abs(bullet[1]) > GRID_LENGTH:
            to_remove.append(i)
            missed_bullets += 1
            if missed_bullets >= 10:  # Trigger game over if 10 bullets are missed
                game_over = True

    for idx in reversed(to_remove):
        bullets.pop(idx)

def check_collisions():
    pass

def animate_enemies():
    for idx in range(len(enemy_scale)):
        enemy_scale[idx] += 0.01 * scaling_dir[idx]
        if enemy_scale[idx] >= 1.2:
            scaling_dir[idx] = -1
        elif enemy_scale[idx] <= 0.8:
            scaling_dir[idx] = 1

def draw_checkered_floor():
    square_size = 50
    for i in range(-GRID_LENGTH // 2, GRID_LENGTH // 2, square_size):
        for j in range(-GRID_LENGTH // 2, GRID_LENGTH // 2, square_size):
            glPushMatrix()
            glTranslatef(i, j, 0)
            if (i // square_size + j // square_size) % 2 == 0:
                glColor3f(0.5, 0, 0.5)  # Purple color
            else:
                glColor3f(1, 1, 1)  # White color
            glBegin(GL_QUADS)
            glVertex3f(0, 0, 0)
            glVertex3f(square_size, 0, 0)
            glVertex3f(square_size, square_size, 0)
            glVertex3f(0, square_size, 0)
            glEnd()
            glPopMatrix()

def draw_walls():
    wall_height = 300
    wall_thickness = 50
    colors = [(0, 1, 1), (1, 1, 0), (0, 0, 1), (0.5, 1, 0.5)]  # Cyan, Yellow, Blue, Light Green

    # Cyan wall (left)
    glPushMatrix()
    glColor3f(*colors[0])
    glTranslatef(-GRID_LENGTH, 0, 0)
    glScalef(wall_thickness, GRID_LENGTH * 2, wall_height)
    glutSolidCube(50)
    glPopMatrix()

    # Yellow wall (right)
    glPushMatrix()
    glColor3f(*colors[1])
    glTranslatef(GRID_LENGTH, 0, 0)
    glScalef(wall_thickness, GRID_LENGTH * 2, wall_height)
    glutSolidCube(50)
    glPopMatrix()

    # Blue wall (top)
    glPushMatrix()
    glColor3f(*colors[2])
    glTranslatef(0, GRID_LENGTH, 0)
    glScalef(GRID_LENGTH * 2, wall_thickness, wall_height)
    glutSolidCube(50)
    glPopMatrix()

    # Light Green wall (bottom)
    glPushMatrix()
    glColor3f(*colors[3])
    glTranslatef(0, -GRID_LENGTH, 0)
    glScalef(GRID_LENGTH * 2, wall_thickness, wall_height)
    glutSolidCube(50)
    glPopMatrix()


# GLUT Functions


def keyboardListener(key, x, y):
    global player_angle, cheat_mode, cheat_vision, first_person

    if game_over:
        if key == b'r':
            reset_game()
        return

    # Player movement logic based on angle
    move_distance = 5  # How much the player moves per key press

    if key == b'w':  # Move forward along the player's facing direction (Y-axis)
        player_pos[0] += move_distance * math.cos(math.radians(player_angle))
        player_pos[1] += move_distance * math.sin(math.radians(player_angle))
    if key == b's':  # Move backward along the player's facing direction (Y-axis)
        player_pos[0] -= move_distance * math.cos(math.radians(player_angle))
        player_pos[1] -= move_distance * math.sin(math.radians(player_angle))
    if key == b'a':  # Rotate player counterclockwise
        player_angle += 5  # Rotate by 5 degrees counterclockwise
    if key == b'd':  # Rotate player clockwise
        player_angle -= 5  # Rotate by 5 degrees clockwise

    if key == b'c':
        cheat_mode = not cheat_mode
    if key == b'v':
        cheat_vision = not cheat_vision

def specialKeyListener(key, x, y):
    global camera_pos
    camx, camy, camz = camera_pos

    if key == GLUT_KEY_UP:
        camz += 10
    if key == GLUT_KEY_DOWN:
        camz -= 10
    if key == GLUT_KEY_LEFT:
        camx -= 10
    if key == GLUT_KEY_RIGHT:
        camx += 10

    camera_pos = (camx, camy, camz)

def mouseListener(button, state, x, y):
    global first_person

    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        if not game_over:
            bullets.append([player_pos[0], player_pos[1], player_pos[2] + 70, player_angle])
    if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        first_person = not first_person

def idle():
    global player_angle
    move_bullets()
    move_enemies()
    animate_enemies()
    check_collisions()

    # If cheat mode is enabled, automatically rotate the gun and fire bullets at enemies
    if cheat_mode:
        player_angle += 1  # Rotate the gun automatically
        for enemy in enemies:
            bullets.append([player_pos[0], player_pos[1], player_pos[2] + 70, player_angle])

    glutPostRedisplay()

def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 1000, 800)

    setupCamera()

    # Draw the checkered floor
    draw_checkered_floor()

    # Draw walls around the floor
    draw_walls()

    draw_player()

    for bullet in bullets:
        draw_bullet(*bullet[:3])

    for idx, enemy in enumerate(enemies):
        draw_enemy(enemy[0], enemy[1], enemy[2], enemy_scale[idx])

    draw_text(10, 770, f"Life: {life}")
    draw_text(10, 740, f"Missed Bullets: {missed_bullets}")
    draw_text(10, 710, f"Score: {score}")  # Show score on the left corner
    if game_over:
        draw_text(400, 400, "GAME OVER! Press R to Restart")

    glutSwapBuffers()


# Main


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(1000, 800)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"Bullet Frenzy 3D Game by Yeasin")
    glEnable(GL_DEPTH_TEST)

    reset_game()

    glutDisplayFunc(showScreen)
    glutKeyboardFunc(keyboardListener)
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)
    glutMainLoop()

if __name__ == "__main__":
    main()
