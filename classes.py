import db_funcs
import SimpleGUICS2Pygame.simpleguics2pygame as simplegui

STATES = {"idle": 0, "kick": 1, "punch": 2, "block": 3, "ult": 4}

class Player:
    def __init__(self, charname, pos, control, facing):
        self.char = charname
        self.pos = pos
        self.vel = 0
        self.height = 128
        self.width = 128
        self.orient = facing
        self.state = "idle" # Idle, Kick, Punch, Block, Ult
        #self.box = HitHurtBox()
        self.sprites = SpriteSheet(charname)
        self.recovery = 0
        self.health = 1000


    def draw(self, canvas):
        ended = self.sprites.draw(canvas, self.pos, self.state)
        if ended:
            self.state = "idle"
        self.cdCheck()

    def cdCheck(self):
        if 0 < self.recovery <= 1/60:
            self.recovery = 0
        else:
            self.recovery -= 1/60

    def hurt(self, attack):
        dmg = attack.strength
        if dmg <= self.health:
            self.health = 0
        else:
            self.health -= dmg


        
class SpriteSheet:
    def __init__(self, charname):
        self.charname = charname
        self.img = simplegui.load_image(db_funcs.getImage(charname))
        self.numPerRow = db_funcs.getColNums(charname)
        self.frame = 0

    def draw(self, canvas, pos, state):
        # get frame at row and col
        centre = (64 + self.frame*128, 64 + STATES[state]*128)
        canvas.draw_image(self.img, centre, (64, 64), (pos[0], pos[1]), (64, 64))
        self.frame += 1
        if (self.frame == (self.numPerRow[STATES[state]])) and STATES[state] == 0:
            self.frame = 0
            return True
        return False
