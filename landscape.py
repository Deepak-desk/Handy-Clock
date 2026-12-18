import math
import random
import cairo


def scene(area, c, w, h):
    c.scale(w / 900, h / 290)
    rng = random.Random(42)
    def color(hexcode):
        return tuple(bytes.fromhex(hexcode)[i] / 255 for i in range(3))
    def fill(hexcode):
        c.set_source_rgb(*color(hexcode))
        c.fill()
    sky = cairo.LinearGradient(0, 0, 0, 240)
    for y, value in [(0,'514896'),(.44,'ab82d4'),(.76,'ffacaa'),(1,'ffce98')]:
        sky.add_color_stop_rgb(y,*color(value))
    c.set_source(sky)
    c.paint()
    for _ in range(80):
        c.arc(rng.randrange(900), rng.randrange(115), rng.uniform(.35,1.3),0,math.tau)
        c.set_source_rgba(1,1,1,rng.random()*.8)
        c.fill()
    glow = cairo.RadialGradient(672,142,25,672,142,149)
    glow.add_color_stop_rgba(0,1,.8,.5,.65)
    glow.add_color_stop_rgba(1,1,.65,.5,0)
    c.set_source(glow)
    c.paint()
    c.arc(672,142,39,0,math.tau)
    fill('fff2c9')
    for layer,(shade,points) in enumerate([
        ('a16fa8',[150,130,153,110,152,169,126,158,182,147,168,111,138]),
        ('735699',[152,165,145,160,175,141,155,193,204,177,155,161,130]),
        ('4c407e',[135,151,178,164,180,206,196,212,224,203,183,147,124]),
        ('302859',[177,194,188,209,197,227,240,234,250,220,213,179,162]),
        ('191839',[209,216,230,222,240,247,266,272,265,251,231,210,190])]):
        c.move_to(0,300)
        for x in range(901):
            i = min(11,x//75)
            y = points[i]+(points[i+1]-points[i])*(x-i*75)/75
            y += 3*math.sin(x*.09+layer)+1.3*math.sin(x*.24)+rng.uniform(-1,1)
            c.line_to(x,y)
            if layer >= 3 and x%4==0:
                size = rng.uniform(3,14)*(1+max(0,x-740)/55)*(1 if layer==4 else .38)
                for k in range(4):
                    b = size*(.06+.032*k)
                    c.line_to(x-b,y-size*(.6-k*.22))
                    c.line_to(x,y-size*(1-k*.2))
                    c.line_to(x+b,y-size*(.6-k*.22))
                c.line_to(x,y)
        c.line_to(900,300)
        fill(shade)
    fade = cairo.LinearGradient(0,0,570,0)
    fade.add_color_stop_rgba(0,.09,.07,.24,.84)
    fade.add_color_stop_rgba(1,.09,.07,.24,0)
    c.set_source(fade)
    c.paint()
