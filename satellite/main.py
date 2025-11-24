import pgzrun
from random import randint
from time import time


WIDTH=800
HEIGHT=600

TITLE="satellites"

satellites=[]
lines=[]
nextsatellite=0

gameover=False

starttime=0
totaltime=0
endtime=0

satellite_total=20

def create_satellites():
    global starttime
    for count in range(0, satellite_total):
        satellite=Actor("satellite")
        satellite.pos = randint(40,WIDTH-40), randint(40,HEIGHT-40)
        satellites.append(satellite)
    starttime=time()
    

def draw():
    global totaltime
    screen.blit("galaxy",(0,0))
    number=1
    for satellite in satellites:
        screen.draw.text(str(number), (satellite.pos[0], satellite.pos[1]+20))
        satellite.draw()
        number=number+1
    
    for line in lines:
        screen.draw.line(line[0], line[1], (255,255,255))

    if nextsatellite < satellite_total:
        totaltime=time()-starttime
        screen.draw.text(str(round(totaltime, 1)), (10,10), fontsize=30)
    else:
        screen.draw.text(str(round(totaltime, 1)), (10,10), fontsize=30)
    if gameover == True:
        screen.fill("blue")
        screen.draw.text("Game Over, you ran out of time.", center = (400,300), color=("red"), fontsize=(75))
        return
    

def update():
    global gameover
    if time()-starttime>=120:
        gameover=True

def on_mouse_down(pos):
    global nextsatellite, lines

    if nextsatellite < satellite_total:
        if satellites[nextsatellite].collidepoint(pos):
            if nextsatellite:
                lines.append((satellites[nextsatellite-1].pos, satellites[nextsatellite].pos))
            nextsatellite = nextsatellite+1
        else: 
            lines=[]
            nextsatellite=0

    
    
    
create_satellites()

pgzrun.go()

        

        
