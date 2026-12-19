"""Render the Inkframe SVG brand mark into app PNG and Windows ICO files."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
SCALE = 4
SIZE = 256
s = SCALE
im = Image.new("RGBA", (SIZE * s, SIZE * s), (0, 0, 0, 0))
d = ImageDraw.Draw(im)

def xy(points):
    return [(int(x * s), int(y * s)) for x, y in points]

def line(points, fill, width):
    d.line(xy(points), fill=fill, width=int(width * s), joint="curve")

# Restrained graphite app tile, warm paper, and amber folded-page accent.
d.rounded_rectangle((0, 0, SIZE*s-1, SIZE*s-1), radius=48*s, fill="#17181b")
paper = [(69,35),(178,50),(192,195),(93,222),(67,202)]
d.polygon(xy(paper), fill="#eee9e0")
d.line(xy(paper+[paper[0]]), fill="#29292c", width=9*s, joint="curve")
d.polygon(xy([(158,47),(178,50),(181,73)]), fill="#d6a06c")
line([(179,51),(181,72)], "#fff8ee", 4)
line([(70,99),(181,113)], "#29292c", 8)
line([(74,148),(184,159)], "#29292c", 8)
line([(128,106),(120,211)], "#29292c", 8)
# A small ink sweep grounds the page while staying recognizable at taskbar size.
curve=[]
for i in range(31):
    t=i/30
    x=(1-t)**3*44 + 3*(1-t)**2*t*84 + 3*(1-t)*t*t*140 + t**3*206
    y=(1-t)**3*205 + 3*(1-t)**2*t*218 + 3*(1-t)*t*t*226 + t**3*194
    curve.append((x,y))
line(curve,"#d6a06c",7)
line([(52,216),(68,221),(90,224),(120,223)],"#f2d3b0",2)
im=im.resize((1024,1024),Image.Resampling.LANCZOS)
im.save(ROOT/"inkframe-icon.png",optimize=True)
im.save(ROOT/"inkframe.ico",format="ICO",sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
print("Rendered Inkframe PNG and Windows ICO assets")
