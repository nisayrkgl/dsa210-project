"""Run from the project root with Pillow and DejaVu fonts installed."""
import csv, calendar, math
from datetime import date, timedelta
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def rows(file):
    with open('data/'+file+'.csv') as f:
        return list(csv.DictReader(f))

months=rows('pill_use')
events=rows('periods')
flow={r['period_start']:r for r in rows('flow_intensity') if r['period_start']}
days={}
for e in events:
    start=date.fromisoformat(e['period_start'])
    for i in range(int(e['duration_days'])):
        days[start+timedelta(days=i)]=(flow[e['period_start']],i==0)
starts=sorted(date.fromisoformat(s) for s in flow)
gap,left,right=max(((b-a).days,a,b) for a,b in zip(starts,starts[1:]))
assert (len(months),len(starts),gap)==(16,13,72)
S=2
bg='#20162e'; ivory='#fff2df'; gold='#ffcc79'; muted='#c7b9d7'
track='#614d78'; aqua='#50c9bc'
colors={'heavy':'#c32e61','normal':'#ff7891','very_light':'#ffcecd'}
im=Image.new('RGB',(1000*S,1210*S),bg)
d=ImageDraw.Draw(im)
def label(x,y,s,size,color=ivory,anchor='mm',face='Sans'):
    font=ImageFont.truetype('DejaVu'+face+'.ttf',size*S)
    d.text((x*S,y*S),s,font=font,fill=color,anchor=anchor)
def circle(x,y,r,c):
    d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=c)
def point(r,t):
    t=math.radians(t)
    return 500+r*math.cos(t),555+r*math.sin(t)
def arc(r,t,color,w=13):
    d.arc(((500-r-7)*S,(555-r-7)*S,(500+r+7)*S,(555+r+7)*S),t-4.15,t+4.15,color,width=w*S)
label(500,42,'D S A 2 1 0     /     A U G   2 0 2 5    –    N O V   2 0 2 6',16,gold)
label(500,100,'A Rhythm in Rings',62,face='Serif')
label(500,155,'16 months of my menstrual data',23,muted)
for day in [1,5,10,15,20,25,31]:
    label(*point(377,-60+(day-1)*9.4),str(day),17,muted)
for i,row in enumerate(months):
    y,m=map(int,row['month'].split('-'))
    for j in range(calendar.monthrange(y,m)[1]):
        arc(93+17*i,-60+j*9.4,'#32253f',3)
label(500,535,'13',56,gold,face='Serif')
label(500,586,'EPISODES',15,muted)
label(500,954,'One ring per month, oldest at the centre. Read the days clockwise from 1.',21)
for x,y,c,s in [(98,1007,track,'On pill'),(285,1007,aqua,'Off pill'),(480,1007,gold,'First day'),(98,1050,colors['very_light'],'Very light'),(285,1050,colors['normal'],'Normal'),(480,1050,colors['heavy'],'Heavy')]:
    circle(x,y,8,c)
    label(x+19,y,s,19,anchor='lm')
label(663,1007,'★',24,gold)
label(683,1007,'One missed dose',19,anchor='lm')
label(663,1050,'/',24)
label(683,1050,'Assumed normal',19,anchor='lm')
d.line((85*S,1091*S,915*S,1091*S),fill=track,width=2)
label(500,1130,'72 days between starts    ·    25 May — 5 August 2026',25,gold,face='Serif')
label(500,1173,'Gold outlines mark the two starts. Two episode end dates are estimates.',18,muted)
frames=[]
for i,row in enumerate(months):
    y,m=map(int,row['month'].split('-'))
    r=93+17*i
    used=int(row['pill_used'])
    label(495,555-r,calendar.month_abbr[m].upper()+f' {y%100}',14,ivory if used else aqua,'rm')
    for k in range(int(row['missed_pills'] or 0)):
        label(507+14*k,555-r,'★',15,gold)
    count=calendar.monthrange(y,m)[1]
    for j in range(count):
        t=-60+j*9.4
        day=date(y,m,j+1)
        if day in days:
            rec,first=days[day]
            arc(r,t,colors[rec['bleeding_intensity']])
            if rec['intensity_source']=='assumed_normal':
                d.line([tuple(v*S for v in point(r+offset,t+angle)) for offset,angle in [(-6,-1),(6,1)]],fill=bg,width=3)
            if first:
                x,z=point(r,t)
                if day in [left,right]:
                    circle(x,z,10,gold)
                    circle(x,z,7,bg)
                circle(x,z,4.5,gold)
        else:
            arc(r,t,track if used else aqua)
        if (j+1)%5==0 and j<count-2 or j==count-1:
            frames.append(im.resize((900,1089),Image.Resampling.LANCZOS))
out=Path('figures')
out.mkdir(exist_ok=True)
im.save(out/'rhythm.png')
palette=frames[-1].quantize(192)
frames=[frame.quantize(palette=palette,dither=Image.Dither.NONE) for frame in frames]
frames[0].save(out/'rhythm.gif',save_all=True,append_images=frames[1:],duration=[90]*(len(frames)-1)+[5000],loop=0,disposal=1,optimize=False)
