from OpenGL.GL import *
from OpenGL.GLUT import *
import random

player_x = 0
enemy_y = 1
enemy_x = random.choice([-0.5, 0, 0.5])
game_over = False


def draw_square(x, y, c):
    glColor3f(*c)
    glBegin(GL_QUADS)
    glVertex2f(x-0.1, y-0.1)
    glVertex2f(x+0.1, y-0.1)
    glVertex2f(x+0.1, y+0.1)
    glVertex2f(x-0.1, y+0.1)
    glEnd()


def display():
    glClear(GL_COLOR_BUFFER_BIT)

    draw_square(player_x, -0.8, (0, 1, 0))   # player
    draw_square(enemy_x, enemy_y, (1, 0, 0)) # enemy

    glutSwapBuffers()


def update(v):
    global enemy_y, enemy_x, game_over

    if not game_over:
        enemy_y -= 0.02

        if enemy_y < -1:
            enemy_y = 1
            enemy_x = random.choice([-0.5, 0, 0.5])

        if abs(player_x - enemy_x) < 0.2 and abs(enemy_y + 0.8) < 0.2:
            game_over = True

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)


def keyboard(key, x, y):
    global player_x

    if key == b'a':
        player_x -= 0.1
    elif key == b'd':
        player_x += 0.1


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(400, 400)
glutCreateWindow(b"Mini Race")

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutTimerFunc(16, update, 0)

glutMainLoop()