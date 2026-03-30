import pygame as pg
import sys as s
import time as t
import random as rand
from dataclasses import dataclass

pg.init()
# master
res = (800,600)
master = pg.display.set_mode(res)
pg.display.set_caption("Od tak 001")

# Background
back = pg.image.load("back.jpg")

# Struct images x,y, img
@dataclass
class img:
    x: int
    y: int
    img: str = "./"


back = pg.transform.scale(back,(32,32))

# Main loop
run = True
while run:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False
        
        elif event.type == pg.KEYDOWN:
        #     if event.key == pg.K_SPACE:
        #         print("spacja")
            if event.key == pg.K_ESCAPE:
                run = False
    
    master.fill((0,139,139))
    master.blit(back,(0,0))
    # for i in back.get_size()
    pg.display.flip()




# Exit
pg.quit()
s.exit()