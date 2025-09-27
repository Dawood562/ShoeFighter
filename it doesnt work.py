try:
    import simplegui
except ImportError:
    import SimpleGUICS2Pygame.simpleguics2pygame as simplegui

s = simplegui.load_image("https://media.discordapp.net/attachments/655109016095293451/1068181613642518649/DOY.jpg")
print(s, s.get_width(), s.get_height())
def draw(canvas):
    canvas.draw_image(s, (s.get_width()/2,s.get_height()/2), (s.get_width(), s.get_height()), (250, 250), (400, 400))
FRAME = simplegui.create_frame('Sprite States', 500, 500, 150)
FRAME.set_draw_handler(draw)
FRAME.start()
