import SimpleGUICS2Pygame.simpleguics2pygame as simplegui
from classes import *
p1 = Player("FlipFlop", (250, 250), "WASD", "Right")

# Constants to determine where in the program the user is
splash = False
mainMenu = False
lvlSelect = False
inFight = True


# Drawings by type
drawings = {"attacks": [], "players": [p1], "other": []}

# Keep track of drawings in collision
in_collision = []

def draw(canvas):
    if inFight:
        Fight(canvas)
    #elif splash:
    #   splashScreen(canvas)
    #elif mainMenu:
    #   Menu(canvas)
    #elif lvlSelect:
    #   Select(canvas)

def Fight(canvas):
    # Draw all drawings
    for type in drawings:
        for d in drawings[type]:
            d.draw(canvas)

    # Deal with collisions; attacks are first because, if there are no attacks, then there is no need
    # to calculate any collisions
    for a in drawings['attacks']:
        for p in drawings['players']:
            # Check if a collision has been detected and if the owner is not the same person
            if a.hit(p) and a.owner != p:
                # Check that the two are not already in collision
                if set((a, p)) not in in_collision:
                    # Add them to the collision list
                    in_collision.append(set((a, p)))
                    # Deal with animation, velocity change, etc.
                    a.collide()
                    # Take damage, animation, etc.
                    p.hurt(a)


    # Check if any players have 0 health points
    for p in drawings['players']:
        if p.health == 0:
            # The game is over
            pass

FRAME = simplegui.create_frame('Sprite States', 500, 500, 150)
FRAME.set_draw_handler(draw)
FRAME.start()
