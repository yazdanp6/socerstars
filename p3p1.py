import pygame
import numpy as np
import math
import time

class game:
    def __init__(self):
        self.team1goals = 0
        self.team2goals = 0
        self.t1 = []
        self.t2 = []
        self.Allt = []
        self.ball = []
    def isstop(self):
        for i in self.Allt:
            if i.V != 0 :
                return False
        if self.ball[0].V != 0:
            return False
        return True
       
    def addpalayer(self,x,y,w,r,power,team,post):
        z = self.players(x,y,w,r,power, team, post)
        if team == 1:
            self.t1.append(z)
            self.Allt.append(z)
        if team == 2:
            self.Allt.append(z)
            self.t2.append(z)
        if team == 0:
            self.ball.append(z)
            
    class players:
        def __init__(self, x = 0, y = 0, w = 0, r = 0, power = 0, team = 0, post = 0, vx = 0, vy = 0):
            self.firstx = x
            self.firsty = y
            self.x = x
            self.y = y
            self.w = w
            self.vx = vx
            self.vy = vy
            self.r = r
            self.power = power
            self.post = post
            self.team = team
            self.V = math.sqrt(pow(vx, 2) + pow(vy, 2))
            self.lastpos = (0,0)
            
        def setV(self):
            self.V = math.sqrt(pow(self.vx, 2) + pow(self.vy, 2))
            
            
        def move(self, x2, y2):
            self.x = x2
            self.y = y2
            
            
        def friction(self):
            v = self.V - playground.a * self.w / playground.dt
            self.vx = self.vx * v / self.V
            self.vy = self.vy * v / self.V
            self.V = v
            
            
        def check(self):
            if self.V <= 0.1:
                self.V = 0
                self.vx = 0
                self.vy = 0
            
            if self.post == 1:
                if self.y < 295:
                    if self.lastpos == (0,0):
                        self.lastpos = (self.x, self.y+10)
                    if maingame.isstop():
                        self.x = self.lastpos[0]
                        self.y = self.lastpos[1]
                        self.lastpos = (0,0)
                if self.y > 550:
                    if self.lastpos == (0,0):
                        self.lastpos = (self.x, self.y-10)
                    if maingame.isstop():
                        self.x = self.lastpos[0]
                        self.y = self.lastpos[1]
                        self.lastpos = (0,0)
                if self.team == 1:
                    if self.x > 390:
                        if self.lastpos == (0,0):
                            self.lastpos = (self.x-10, self.y)
                        if maingame.isstop():
                            self.x = self.lastpos[0]
                            self.y = self.lastpos[1]
                            self.lastpos = (0,0)
                if self.team == 2:
                    if self.x < 1057:
                        if self.lastpos == (0,0):
                            self.lastpos = (self.x+10, self.y)
                        if maingame.isstop():
                            self.x = self.lastpos[0]
                            self.y = self.lastpos[1]
                            self.lastpos = (0,0) 
                            
                            
            #goalwall-y
            if self.x < 225 + self.r or self.x > 1230 - self.r:
                self.vx = -self.vx
                self.setV()
                self.V = self.V / 20
            
            #goalwall-x
            if self.x < 285 or self.x > 1165:
                if self.y < 333 + self.r or self.y > 510 - self.r:
                    self.vy = -self.vy
                    self.setV()
                    self.V = self.V / 20
                
            #wall-y  
            if self.x < 285 + self.r or self.x > 1165-self.r:
                if self.y <= 333 or self.y >= 510 :
                    if sound_on == 1:
                        if self.team != 0:
                            pygame.mixer.Sound.play(pucks_hit_edge)
                        else:
                            pygame.mixer.Sound.play(ball_hits)
                    self.vx = -self.vx
                    if self.x < 285 + self.r:
                        self.x = self.x + 1
                    if self.x > 1165-self.r:
                        self.x = self.x - 1
                    self.setV()
                    self.V = self.V * 3 / 10 
                
            #wall-x
            if self.y < 167+self.r or self.y > 680-self.r:
                if sound_on == 1:
                    if self.team != 0:
                        pygame.mixer.Sound.play(pucks_hit_edge)
                    else:
                        pygame.mixer.Sound.play(ball_hits)
                self.vy = -self.vy
                if self.y < 167+self.r:
                    self.y = self.y + 1
                if self.y > 680-self.r:
                    self.y = self.y - 1
                self.setV()
                self.V = self.V * 3 / 10 
            
            
            #tir
            if  math.sqrt(pow((self.x - 285), 2) + pow((self.y - 333), 2)) <= self.r + 3 and (self.x - 285)*(self.vx) + (self.y - 333)*(self.vy) < 0:
                if sound_on == 1:
                    if self.team != 0:
                        pygame.mixer.Sound.play(pucks_hit_edge)
                    else:
                        pygame.mixer.Sound.play(ballhitpost)
                        pygame.mixer.Sound.play(almostgoal) 
                t3 = np.arctan((self.y - 333) / (self.x - 285))
                v1x = self.vx * np.cos(t3) + self.vy * np.sin(t3)
                v1y = -self.vx * np.sin(t3) + self.vy * np.cos(t3)
                v1xp = (v1x * (self.w - 10000)) / (self.w + 10000)
                self.vx = v1xp * np.cos(t3) - v1y * np.sin(t3)
                self.vy = v1xp * np.sin(t3) + v1y * np.cos(t3)
                self.setV()
                self.V = self.V / 4
            if math.sqrt(pow((self.x - 285), 2) + pow((self.y - 510), 2)) <= self.r + 3 and (self.x - 285)*(self.vx) + (self.y - 510)*(self.vy) < 0:
                if sound_on == 1:
                    if self.team != 0:
                        pygame.mixer.Sound.play(pucks_hit_edge)
                    else:
                        pygame.mixer.Sound.play(ballhitpost)
                        pygame.mixer.Sound.play(almostgoal)
                t3 = np.arctan((self.y - 510) / (self.x - 285))
                v1x = self.vx * np.cos(t3) + self.vy * np.sin(t3)
                v1y = -self.vx * np.sin(t3) + self.vy * np.cos(t3)
                v1xp = (v1x * (self.w - 10000)) / (self.w + 10000)
                self.vx = v1xp * np.cos(t3) - v1y * np.sin(t3)
                self.vy = v1xp * np.sin(t3) + v1y * np.cos(t3)
                self.setV()
                self.V = self.V / 4
            if math.sqrt(pow((self.x - 1165), 2) + pow((self.y - 510), 2)) <= self.r + 3 and (self.x - 1165)*(self.vx) + (self.y - 510)*(self.vy) < 0 :
                if sound_on == 1:
                    if self.team != 0:
                        pygame.mixer.Sound.play(pucks_hit_edge)
                    else:
                        pygame.mixer.Sound.play(ballhitpost)
                        pygame.mixer.Sound.play(almostgoal) 
                t3 = np.arctan((self.y - 510) / (self.x - 1165))
                v1x = self.vx * np.cos(t3) + self.vy * np.sin(t3)
                v1y = -self.vx * np.sin(t3) + self.vy * np.cos(t3)
                v1xp = (v1x * (self.w - 10000)) / (self.w + 10000)
                self.vx = v1xp * np.cos(t3) - v1y * np.sin(t3)
                self.vy = v1xp * np.sin(t3) + v1y * np.cos(t3)
                self.setV()
                self.V = self.V / 4
            if math.sqrt(pow((self.x - 1165), 2) + pow((self.y - 333), 2)) <= self.r + 3 and (self.x - 1165)*(self.vx) + (self.y - 333)*(self.vy) < 0:
                if sound_on == 1:
                    if self.team != 0:
                        pygame.mixer.Sound.play(pucks_hit_edge)
                    else:
                        pygame.mixer.Sound.play(ballhitpost)
                        pygame.mixer.Sound.play(almostgoal)        
                t3 = np.arctan((self.y - 333) / (self.x - 1165))
                v1x = self.vx * np.cos(t3) + self.vy * np.sin(t3)
                v1y = -self.vx * np.sin(t3) + self.vy * np.cos(t3)
                v1xp = (v1x * (self.w - 10000)) / (self.w + 10000)
                self.vx = v1xp * np.cos(t3) - v1y * np.sin(t3)
                self.vy = v1xp * np.sin(t3) + v1y * np.cos(t3)
                self.setV()
                self.V = self.V / 4
            
            #left goal respon
            if self.power != 0:
                if self.x <= 287 and maingame.isstop():
                    for i in range(337,600):
                        if int(self.y)-self.r- i + 280 >= 295:
                            l = int(self.y)-self.r- i + 280
                        else :
                            l = 295
                        if int(self.y)+self.r + i - 280 <= 550:
                            r = int(self.y)+self.r + i - 280
                        else:
                            r = 550
                        for j in range(l, r):
                            flag = 0
                            if math.sqrt(pow((maingame.ball[0].x - i), 2) + pow((maingame.ball[0].y - j), 2)) <= self.r + maingame.ball[0].r:
                                flag = 1
                                continue
                            for t in maingame.t1:
                                if t.x == self.x and t.y == self.y :
                                    continue
                                if math.sqrt(pow((t.x - i), 2) + pow((t.y - j), 2)) <= self.r + t.r:
                                    flag = 1
                                    break
                            for t in maingame.t2:
                                if t.x == self.x and t.y == self.y :
                                    continue
                                if math.sqrt(pow((t.x - i), 2) + pow((t.y - j), 2)) <= self.r + t.r:
                                    flag = 1
                                    break
                            if flag == 0:
                                self.x = i
                                self.y = j
                                return
                #rigth goal respon
                if self.x >= 1165 and maingame.isstop():
                    for i in range(1115,800,-1):
                        if int(self.y)-self.r- 1165 + i >= 295:
                            l = int(self.y)-self.r- 1165 + i
                        else :
                            l = 295
                        if int(self.y) + self.r + 1165 - i >= 550:
                            r = int(self.y) + self.r + 1165 - i
                        else:
                            r = 550
                        for j in range(l, r):
                            flag = 0
                            if math.sqrt(pow((maingame.ball[0].x - i), 2) + pow((maingame.ball[0].y - j), 2)) <= self.r + maingame.ball[0].r:
                                flag = 1
                                continue
                            for t in maingame.Allt:
                                if t.x == self.x and t.y == self.y :
                                    continue
                                if math.sqrt(pow((t.x - i), 2) + pow((t.y - j), 2)) <= self.r + t.r:
                                    flag = 1
                                    break
                            if flag == 0:
                                self.x = i
                                self.y = j
                                return
            
        def rotate(self,A):
            if A.x - self.x != 0:
                t3 = np.arctan((A.y - self.y) / (A.x - self.x))
            else:
                t3 = 1000
            v1x = self.vx * np.cos(t3) + self.vy * np.sin(t3)
            v1y = -self.vx * np.sin(t3) + self.vy * np.cos(t3)
            v2x = A.vx * np.cos(t3) + A.vy * np.sin(t3)
            v2y = -A.vx * np.sin(t3) + A.vy * np.cos(t3)
            v1xp = (v1x * (self.w - A.w) + 2 * A.w * v2x) / (self.w + A.w)
            v2xp = (v2x * (A.w - self.w) + 2 * self.w * v1x) / (self.w + A.w)
            self.vx = v1xp * np.cos(t3) - v1y * np.sin(t3)
            self.vy = v1xp * np.sin(t3) + v1y * np.cos(t3)
            A.vx = v2xp * np.cos(t3) - v2y * np.sin(t3)
            A.vy = v2xp * np.sin(t3) + v2y * np.cos(t3)
            self.setV()
            A.setV()  
    
    def begin(self):
        for t in self.Allt:
            t.x = t.firstx
            t.y = t.firsty
            t.vx = 0
            t.vy = 0 
            t.V = 0
        self.ball[0].x = self.ball[0].firstx
        self.ball[0].y = self.ball[0].firsty
        self.ball[0].vx = 0
        self.ball[0].vy = 0
        self.ball[0].V = 0
        
    def play(self, t1, t2, ball):
        window.blit(ball , (self.ball[0].x - 16, self.ball[0].y - 16))
        for t in maingame.t1:
            if t.V != 0:
                t.friction()
            t.move(t.x + t.vx / playground.dt, t.y + t.vy / playground.dt)
            if t.post != 2: 
                window.blit(t1, (t.x - 52, t.y - 54))
            else:
                t12 = pygame.transform.scale(t1, (130, 130))
                window.blit(t12, (t.x - 68, t.y - 69))
        for t in maingame.t2:
            if t.V != 0:
                t.friction()
            t.move(t.x + t.vx / playground.dt, t.y + t.vy / playground.dt)
            if t.post != 2: 
                window.blit(t2, (t.x - 52, t.y - 54))
            else:
                t22 = pygame.transform.scale(t2, (130, 130))
                window.blit(t22, (t.x - 68, t.y - 69))
                #pygame.draw.circle(window, (0,0,0), (t.x, t.y), t.r)
        if self.ball[0].V != 0:
            self.ball[0].friction()
        self.ball[0].move(self.ball[0].x + self.ball[0].vx / playground.dt, self.ball[0].y + self.ball[0].vy / playground.dt)
        
        for t in maingame.t1:
            if t.post != 2:
                window.blit(team1, (t.x-33, t.y-43))
            else:
                window.blit(team1b, (t.x-45, t.y-56))
        for t in maingame.t2:
            if t.post != 2:
                window.blit(team2, (t.x-33, t.y-43))
            else:
                window.blit(team2b, (t.x-45, t.y-56))
               
    def tuch(self):
        for A1 in self.Allt:
            if math.sqrt(pow((A1.x - self.ball[0].x), 2) + pow((A1.y - self.ball[0].y), 2)) <= A1.r + self.ball[0].r  and (A1.x - self.ball[0].x)*(A1.vx - self.ball[0].vx) + (A1.y - self.ball[0].y)*(A1.vy - self.ball[0].vy) < 0:
                if sound_on == 1:
                    pygame.mixer.Sound.play(ball_hits)
                A1.rotate(self.ball[0])
        for A1 in range(0, len(self.Allt)):
            for A2 in range(A1 +1, len(self.Allt)):
                if math.sqrt(pow((self.Allt[A1].x - self.Allt[A2].x), 2) + pow((self.Allt[A1].y - self.Allt[A2].y), 2)) <= self.Allt[A1].r + self.Allt[A2].r and (self.Allt[A1].x - self.Allt[A2].x)*(self.Allt[A1].vx - self.Allt[A2].vx) + (self.Allt[A1].y - self.Allt[A2].y)*(self.Allt[A1].vy - self.Allt[A2].vy) < 0:
                    if sound_on == 1:
                        pygame.mixer.Sound.play(pucks_hitting)
                    self.Allt[A1].rotate(self.Allt[A2])
                
    def goalcheck(self):
        if self.ball[0].x + self.ball[0].r <= 285:
            return 1
        if self.ball[0].x - self.ball[0].r >= 1165:
            return 2
        return 0
class ground:
    def __init__(self, a, dt):
        self.a = a
        self.dt = dt
        

pygame.init()
pygame.mixer.init()
pygame.font.init()
pygame.font.get_init()
font = pygame.font.SysFont('./digital.ttf', 100)
fontname = pygame.font.SysFont('./digital.ttf', 50)
mapchoose = fontname.render("Choose playground", 1, (200, 200, 0))
player1choose = fontname.render("Choose your team player1", 1, (200, 200, 0))
player2choose = fontname.render("Choose your team player2", 1, (200, 200, 0))
player1 = fontname.render("Player 1", 1, (0, 150, 0))
player2 = fontname.render("Player 2", 1, (0, 150, 0))
mapchooserec = mapchoose.get_rect()
teamchoose = player1choose.get_rect()
playerrec1 = player1.get_rect()
playerrec2 = player2.get_rect()

whistle = pygame.mixer.Sound('./sounds/whistle.mp3')
button = pygame.mixer.Sound('./sounds/button.mp3')
pucks_hitting = pygame.mixer.Sound('./sounds/pucks_hitting.mp3')
pucks_hit_edge = pygame.mixer.Sound('./sounds/pucks_hit_edge.mp3')
ball_hits = pygame.mixer.Sound('./sounds/ball_hits.mp3')
ballhitpost = pygame.mixer.Sound('./sounds/ballHitspost.mp3')
foul = pygame.mixer.Sound('./sounds/foul.mp3')
goalsound = pygame.mixer.Sound('./sounds/goalsound.mp3')
end = pygame.mixer.Sound('./sounds/end.mp3')
turnchange = pygame.mixer.Sound('./sounds/turnchange.mp3')
almostgoal = pygame.mixer.Sound('./sounds/almostgoal.mp3')

mapchooserec.center = (725, 30)
teamchoose.center = (725, 30)
playerrec1.center = (500, 30)
playerrec2.center = (950, 30)

window = pygame.display.set_mode((1450,750))
clock = pygame.time.Clock()

running = True

berlinfield = pygame.image.load('./pngs/BerlinField.png')
ArgentinaField = pygame.image.load('./pngs/ArgentinaField.png')
BrazilField = pygame.image.load('./pngs/BrazilField.png')
CrownArenaField = pygame.image.load('./pngs/CrownArenaField.png')
Street = pygame.image.load('./pngs/Street.png')
GreyStreet = pygame.image.load('./pngs/GreyStreet.png')
ItalyField = pygame.image.load('./pngs/ItalyField.png')
KoreaField = pygame.image.load('./pngs/KoreaField.png')

t1 = pygame.image.load('./pngs/team1player.png')
t2 = pygame.image.load('./pngs/team2player.png')
t1 = pygame.transform.scale(t1, (100, 100))
t2 = pygame.transform.scale(t2, (100, 100))

united = pygame.image.load('./pngs/United.png')
city = pygame.image.load('./pngs/City.png')
Barcelona = pygame.image.load('./pngs/Barcelona.png')
Madrid = pygame.image.load('./pngs/Madrid.png')
Bayern = pygame.image.load('./pngs/Bayern.png')
Paris = pygame.image.load('./pngs/Paris.png')
Inter = pygame.image.load('./pngs/Inter.png')
Chelsea = pygame.image.load('./pngs/Chelsea.png')

united = pygame.transform.scale(united, (66, 66))
city = pygame.transform.scale(city, (66, 66))
Barcelona = pygame.transform.scale(Barcelona, (66, 66))
Madrid = pygame.transform.scale(Madrid, (66, 66))
Bayern = pygame.transform.scale(Bayern, (66, 66))
Paris = pygame.transform.scale(Paris, (66, 66))
Inter = pygame.transform.scale(Inter, (66, 66))
Chelsea = pygame.transform.scale(Chelsea, (66, 66))

city2 = pygame.transform.scale(city, (90, 90))
united2 = pygame.transform.scale(united, (90, 90))
Barcelona2 = pygame.transform.scale(Barcelona, (90, 90))
Madrid2 = pygame.transform.scale(Madrid, (90, 90))
Bayern2 = pygame.transform.scale(Bayern, (90, 90))
Paris2 = pygame.transform.scale(Paris, (90, 90))
Inter2 = pygame.transform.scale(Inter, (90, 90))
Chelsea2 = pygame.transform.scale(Chelsea, (90, 90))

ballimg = pygame.image.load('./pngs/ball.png')
ballimg = pygame.transform.scale(ballimg, (30, 30))
upGoal = pygame.image.load('./pngs/upGoal.png')
downGoal = pygame.image.load('./pngs/downGoal.png')
upGoalr = pygame.transform.flip(upGoal, 1, 0)
downGoalr = pygame.transform.flip(downGoal, 1, 0)
goalsr = pygame.image.load('./pngs/goalsr.png')
goalsl = pygame.image.load('./pngs/goalsl.png')
goalsl = pygame.transform.rotate(goalsl, 90)
goalsr = pygame.transform.rotate(goalsr, 90)
goalsrr = pygame.transform.flip(goalsr, 1, 0)
goalsll = pygame.transform.flip(goalsl, 1, 0)

miniberlinfield = pygame.transform.scale(berlinfield, (290,280))
berlinfield = pygame.transform.scale(berlinfield, (725,700))
berlinfieldr = pygame.transform.flip(berlinfield, 1, 0)

miniArgentinaField = pygame.transform.scale(ArgentinaField, (290,280))
ArgentinaField = pygame.transform.scale(ArgentinaField, (725, 700))
ArgentinaFieldr = pygame.transform.flip(ArgentinaField, 1, 0)

miniBrazilField = pygame.transform.scale(BrazilField, (290,280))
BrazilField = pygame.transform.scale(BrazilField, (725, 700))
BrazilFieldr = pygame.transform.flip(BrazilField, 1, 0)

miniCrownArenaField = pygame.transform.scale(CrownArenaField, (290,280))
CrownArenaField = pygame.transform.scale(CrownArenaField, (725, 700))
CrownArenaFieldr = pygame.transform.flip(CrownArenaField, 1, 0)

miniStreet = pygame.transform.scale(Street, (290, 280))
Street = pygame.transform.scale(Street, (725,700))
streetr = pygame.transform.flip(Street, 1, 0)

miniGreyStreet = pygame.transform.scale(GreyStreet, (290, 280))
GreyStreet = pygame.transform.scale(GreyStreet, (725, 700))
GreyStreetr = pygame.transform.flip(GreyStreet, 1, 0)

miniItalyField = pygame.transform.scale(ItalyField, (290, 280))
ItalyField = pygame.transform.scale(ItalyField, (725, 700))
ItalyFieldr = pygame.transform.flip(ItalyField, 1, 0)

miniKoreaField = pygame.transform.scale(KoreaField, (290, 280))
KoreaField = pygame.transform.scale(KoreaField, (725, 700))
KoreaFieldr = pygame.transform.flip(KoreaField, 1, 0)

shadow = pygame.image.load('./pngs/Shadow.png')
shadow = pygame.transform.scale(shadow, (1450, 900))
skin = pygame.image.load('./pngs/Skin.png')
skin = pygame.transform.scale(skin, (130, 130))
skin2 = pygame.transform.scale(skin, (160, 160))
avatar = pygame.image.load('./pngs/Avatar.png')
avatar = pygame.transform.scale(avatar, (70,70))
goalc = pygame.image.load('./pngs/goal.png')
restart = pygame.image.load('./pngs/restart.png')
close = pygame.image.load('./pngs/close.png')
mute = pygame.image.load('./pngs/mute.png')
unmute = pygame.image.load('./pngs/unmute.png')
close = pygame.transform.scale(close, (30,30))
mute = pygame.transform.scale(mute, (30, 30))
unmute = pygame.transform.scale(unmute, (30, 30))

playground = ground(20,60)
maingame = game()

maingame.addpalayer(350, 420, 30, 33, 4, 1, 1)
maingame.addpalayer(500, 420, 50, 45, 4, 1, 2)
maingame.addpalayer(420, 270, 50, 45, 4, 1, 2)
maingame.addpalayer(420, 570, 50, 45, 4, 1, 2)
maingame.addpalayer(600, 470, 30, 33, 5, 1, 3)
maingame.addpalayer(600, 380, 30, 33, 5, 1, 3)

maingame.addpalayer(1100, 420, 30, 33, 4, 2, 1)
maingame.addpalayer(950, 420, 30, 45, 4, 2, 2)
maingame.addpalayer(1030, 270, 30, 45, 4, 2, 2)
maingame.addpalayer(1030, 570, 30, 45, 4, 2, 2)
maingame.addpalayer(850, 470, 30, 33, 5, 2, 3)
maingame.addpalayer(850, 380, 30, 33, 5, 2, 3)

maingame.addpalayer(725, 425, 10, 15, 0 , 0, 0)

flaggoal = 0
flag = 0
x1 = 0
y1 = 0
goal = 0
tmp = maingame.players()
tmps = 1
turn = 1
map = 1
teamselect = 0
first_shot = 2
sound_on = 1
while running:
    events = pygame.event.get()
    for event in events:
        
        if(event.type == pygame.QUIT):
            running = False
        
        elif(event.type == pygame.MOUSEBUTTONDOWN ):
            (x, y) = pygame.mouse.get_pos()
            
            if x <= 1390 and x >= 1360 and y <= 40 and y >= 10:
                maingame.team1goals = 0
                maingame.team2goals = 0
                map = 1
                turn = 1
                first_shot = 2
                maingame.begin()
                
            if x <= 1430 and x >= 1400 and y <= 40 and y >= 10:
                running = False
            
            if 1320 <= x and x <= 1350 and 10 <= y and y <= 40:
                if sound_on == 1:
                    sound_on = 0
                else:
                    sound_on = 1
                
            if map == 1:
                if 100 <= x and x <= 390 and 150 <= y and y <= 430:
                    field = berlinfield
                    fieldr = berlinfieldr
                    map = 0
                    teamselect = 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 400 <= x and x <= 690 and 150 <= y and y <= 430:
                    field = ArgentinaField
                    fieldr = ArgentinaFieldr
                    map = 0
                    teamselect = 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 700 <= x and x <= 990 and 150 <= y and y <= 430:
                    field = BrazilField
                    fieldr = BrazilFieldr
                    map = 0
                    teamselect = 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 1000 <= x and x <= 1290 and 150 <= y and y <= 430:
                    field = CrownArenaField
                    fieldr = CrownArenaFieldr
                    map = 0
                    teamselect = 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 100 <= x and x <= 390 and 450 <= y and y <= 730:
                    field = Street
                    fieldr = streetr
                    map = 0
                    teamselect = 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 400 <= x and x <= 690 and 450 <= y and y <= 730:
                    field = GreyStreet
                    fieldr = GreyStreetr
                    map = 0
                    teamselect = 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 700 <= x and x <= 990 and 450 <= y and y <= 730:
                    field = ItalyField
                    fieldr = ItalyFieldr
                    map = 0
                    teamselect = 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 1000 <= x and x <= 1290 and 450 <= y and y <= 730:
                    field = KoreaField
                    fieldr = KoreaFieldr
                    map = 0
                    teamselect = 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
            
            elif teamselect == 1 :
                if 100 <= x and x <= 200 and 200 <= y and y <= 300:
                    team1 = Barcelona
                    team1b = Barcelona2
                    teamselect = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 250 <= x and x <= 350 and 200 <= y and y <= 300:
                    team1 = Madrid
                    team1b = Madrid2
                    teamselect = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 400 <= x and x <= 500 and 200 <= y and y <= 300:
                    team1 = Bayern
                    team1b = Bayern2
                    teamselect = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 550 <= x and x <= 650 and 200 <= y and y <= 300:
                    team1 = Paris
                    team1b = Paris2
                    teamselect = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 700 <= x and x <= 800 and 200 <= y and y <= 300:
                    team1 = city
                    team1b = city2
                    teamselect = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 850 <= x and x <= 950 and 200 <= y and y <= 300:
                    team1 = united
                    team1b = united2
                    teamselect = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 1000 <= x and x <= 1100 and 200 <= y and y <= 300:
                    team1 = Chelsea
                    team1b = Chelsea2
                    teamselect = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
                if 1150 <= x and x <= 1250 and 200 <= y and y <= 300:
                    team1 = Inter
                    team1b = Inter2
                    teamselect = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(button)
            elif teamselect == 2:
                if 100 <= x and x <= 200 and 200 <= y and y <= 300:
                    if team1 != Barcelona:
                        team2 = Barcelona
                        team2b = Barcelona2
                        teamselect = 0
                        if sound_on == 1:
                            pygame.mixer.Sound.play(button)
                if 250 <= x and x <= 350 and 200 <= y and y <= 300:
                    if team1 != Madrid:
                        team2 = Madrid
                        team2b = Madrid2
                        teamselect = 0
                        if sound_on == 1:
                            pygame.mixer.Sound.play(button)
                if 400 <= x and x <= 500 and 200 <= y and y <= 300:
                    if team1 != Bayern:
                        team2 = Bayern
                        team2b = Bayern2
                        teamselect = 0 
                        if sound_on == 1:
                            pygame.mixer.Sound.play(button)
                if 550 <= x and x <= 650 and 200 <= y and y <= 300:
                    if team1 != Paris:
                        team2 = Paris
                        team2b = Paris2
                        teamselect = 0
                        if sound_on == 1:
                            pygame.mixer.Sound.play(button)
                if 700 <= x and x <= 800 and 200 <= y and y <= 300:
                    if team1 != city:
                        team2 = city
                        team2b = city2
                        teamselect = 0
                        if sound_on == 1:
                            pygame.mixer.Sound.play(button)
                if 850 <= x and x <= 950 and 200 <= y and y <= 300:
                    if team1 != united:
                        team2 = united
                        team2b = united2
                        teamselect = 0
                        if sound_on == 1:
                            pygame.mixer.Sound.play(button)
                if 1000 <= x and x <= 1100 and 200 <= y and y <= 300:
                    if team1 != Chelsea:
                        team2 = Chelsea
                        team2b = Chelsea2
                        teamselect = 0
                        if sound_on == 1:
                            pygame.mixer.Sound.play(button)
                if 1150 <= x and x <= 1250 and 200 <= y and y <= 300:
                    if team1 != Inter:
                        team2 = Inter
                        team2b = Inter2
                        teamselect = 0
                        if sound_on == 1:
                            pygame.mixer.Sound.play(button)
            else:
                if maingame.isstop():
                    if turn == 1:
                        for t in maingame.t1:
                            if pow((x - t.x),2) + pow((y - t.y),2) <= pow(t.r, 2):
                                x = t.x
                                y = t.y
                                flag = 1
                                tmp = t
                                break
                    if turn == 2:
                        for t in maingame.t2:
                            if pow((x - t.x),2) + pow((y - t.y),2) <= pow(t.r, 2):
                                x = t.x
                                y = t.y
                                flag = 1
                                tmp = t
                                break
                        
        elif(flag == 1):
            
            if(event.type == pygame.MOUSEMOTION):
                (x1, y1) = pygame.mouse.get_pos()
                
            elif(event,type == pygame.MOUSEBUTTONUP):
                (x1,y1) = pygame.mouse.get_pos()
                flag = 2
                
                
    if map == 1:
        pygame.draw.rect(window, (0,0,0), (0,0,1500,800))
        window.blit(mapchoose, mapchooserec)
        window.blit(miniberlinfield, (100, 150))
        window.blit(miniArgentinaField, (400, 150))
        window.blit(miniBrazilField, (700, 150))
        window.blit(miniCrownArenaField, (1000, 150))
        window.blit(miniStreet, (100, 450))
        window.blit(miniGreyStreet, (400, 450))
        window.blit(miniItalyField, (700, 450))
        window.blit(miniKoreaField, (1000, 450))
    
    elif teamselect != 0:
        if teamselect == 1:
            pygame.draw.rect(window, (0,0,0), (0,0,1500,800))
            window.blit(player1choose, teamchoose)
            window.blit(Barcelona2, (100, 200))
            window.blit(Madrid2, (250, 200))
            window.blit(Bayern2, (400, 200))
            window.blit(Paris2, (550, 200))
            window.blit(city2, (700, 200))
            window.blit(united2, (850, 200))
            window.blit(Chelsea2, (1000, 200))
            window.blit(Inter2, (1150, 200))
        if teamselect == 2:
            pygame.draw.rect(window, (0,0,0), (0,0,1500,800))
            window.blit(player2choose, teamchoose)
            window.blit(Barcelona2, (100, 200))
            window.blit(Madrid2, (250, 200))
            window.blit(Bayern2, (400, 200))
            window.blit(Paris2, (550, 200))
            window.blit(city2, (700, 200))
            window.blit(united2, (850, 200))
            window.blit(Chelsea2, (1000, 200))
            window.blit(Inter2, (1150, 200))
        
    else:
        pygame.draw.rect(window, (0, 0, 0), (0, 0, 1450, 800))
        if sound_on == 1:
            window.blit(unmute, (1320, 10))
        else:
            window.blit(mute, (1320, 10))
        window.blit(restart, (1360, 10))
        window.blit(close, (1400, 10))
        window.blit(field, (0,50))
        window.blit(fieldr, (725, 50))
        pygame.draw.circle(window, (255, 255, 255), (725, 425), 15)
        window.blit(avatar, (570,10))
        window.blit(avatar, (810,10))
        if maingame.isstop():
            if tmps != turn:
                if sound_on == 1:
                    pygame.mixer.Sound.play(turnchange)
                tmps = turn
            if turn == 1:
                for t in maingame.t1:
                    if t.post != 2:
                        window.blit(skin, (t.x-65, t.y-65))
                    else:
                        window.blit(skin2, (t.x-79, t.y-75))
            if turn == 2:
                for t in maingame.t2:
                    if t.post != 2:
                        window.blit(skin, (t.x-65, t.y-65))
                    else:
                        window.blit(skin2, (t.x-79, t.y-75))
        window.blit(downGoal, (219, 298))
        window.blit(downGoalr, (1166, 298))
        text = font.render(str(maingame.team1goals) + ':' + str(maingame.team2goals), 1, (0, 255, 0))
        
        if maingame.ball[0].V != 0:
            tmpb = maingame.ball[0]
            pygame.draw.polygon(window, (255, 255, 255), [(tmpb.x - tmpb.vx/10, tmpb.y - tmpb.vy/10), (tmpb.x + (-tmpb.vy)/70, tmpb.y - (-tmpb.vx)/70), (tmpb.x - (-tmpb.vy)/70, tmpb.y + (-tmpb.vx)/70)])
        for t in maingame.Allt:
            if t.V != 0:
                xz = t.x - t.vx/t.power
                yz = t.y - t.vy/t.power
                if t.team == 1:
                    pygame.draw.polygon(window, (0, 0, 255), [(xz, yz), (t.x + (yz - t.y)/7, t.y - (xz - t.x)/7), (t.x - (yz - t.y)/7, t.y + (xz - t.x)/7)])
                else:
                    pygame.draw.polygon(window, (255, 0, 0), [(xz, yz), (t.x + (yz - t.y)/7, t.y - (xz - t.x)/7), (t.x - (yz - t.y)/7, t.y + (xz - t.x)/7)])
        
        window.blit(player1, playerrec1)
        window.blit(player2, playerrec2)
        textrec = text.get_rect()
        textrec.center = (725, 50)
        window.blit(text, textrec)
        maingame.play(t1, t2, ballimg)

        # pygame.draw.line(window, (0,0,0), (0,295), (1400,295))
        # pygame.draw.line(window, (255,0,0), (0,167), (1400,167))
        # pygame.draw.line(window, (255,0,0), (0,680), (1400,680))
        # pygame.draw.line(window, (0,0,0), (0,550), (1400,550))
        # pygame.draw.line(window, (255,0,0), (1057,0), (1057,800))
        # pygame.draw.line(window, (255,0,0), (285,0), (285,800))
        # pygame.draw.line(window, (255,0,0), (1165,0), (1165,800))
        # pygame.draw.line(window, (255,0,0), (1230,333), (1230,510),5)
        # pygame.draw.line(window, (255,0,0), (390,0), (390,800))
        # pygame.draw.line(window, (255,255,0), (0,333), (1400,333))
        # pygame.draw.line(window, (255,255,0), (0,510), (1400,510))
        
        if flaggoal == 0:
            goal = maingame.goalcheck()
            if goal:
                if first_shot == 0:
                    if goal == 1:
                        turn = 1
                        first_shot = 2
                        maingame.team2goals += 1
                    if goal == 2:
                        turn = 2
                        first_shot = 2
                        maingame.team1goals += 1
                    if sound_on == 1:
                        pygame.mixer.Sound.play(whistle)
                        pygame.mixer.Sound.play(goalsound)
                    flaggoal = 1
                elif maingame.isstop():
                    first_shot = 2
                    if sound_on == 1:
                        pygame.mixer.Sound.play(foul)
                    maingame.begin()
        
        if flaggoal == 1:
            window.blit(goalc, (480,0)) 
            
        if flaggoal == 1 and maingame.isstop():
            flaggoal = 0  
            if maingame.team1goals == 3 or maingame.team2goals == 3:
                if sound_on == 1:
                    pygame.mixer.Sound.play(end)
                time.sleep(3)
                running = False
            maingame.begin()
        
        for t in maingame.Allt:    
            t.check()
        maingame.ball[0].check()
        maingame.tuch()
        
        if flag == 1:
            x = tmp.x
            y = tmp.y
            if math.sqrt(pow((x-x1), 2) + pow((y-y1), 2)) > 200:
                z = math.sqrt(pow((x-x1), 2) + pow((y-y1), 2)) - 200
                xp = (x - x1) * z / math.sqrt(pow((x-x1), 2) + pow((y-y1), 2))
                yp = (y - y1) * z / math.sqrt(pow((x-x1), 2) + pow((y-y1), 2))
                x1 = x1 + xp
                y1 = y1 + yp
            
            xp = x + (x - x1) *4/ 5
            yp = y + (y - y1) *4/ 5
            pygame.draw.polygon(window, (200,200,0), 
                        [(x, y), (xp + (yp - y)/16, yp - (xp - x)/16),(xp + (yp - y)/8, yp - (xp - x)/8), 
                        (2 * x - x1, 2 * y - y1), (xp - (yp - y)/8, yp + (xp - x)/8), (xp - (yp - y)/16, yp + (xp - x)/16)]) 
        
        if flag == 2:
            x = tmp.x
            y = tmp.y
            if math.sqrt(pow((x-x1), 2) + pow((y-y1), 2)) > 200:
                z = math.sqrt(pow((x-x1), 2) + pow((y-y1), 2)) - 200
                xp = (x - x1) * z / math.sqrt(pow((x-x1), 2) + pow((y-y1), 2))
                yp = (y - y1) * z / math.sqrt(pow((x-x1), 2) + pow((y-y1), 2))
                x1 = x1 + xp
                y1 = y1 + yp
            if math.sqrt(pow((x-x1), 2) + pow((y-y1), 2)) > 15:
                tmp.vx = tmp.power * (tmp.x-x1)
                tmp.vy = tmp.power * (tmp.y-y1)
                tmp.setV()
                if turn == 1:
                    turn = 2
                else :
                    turn = 1
                if first_shot == 2:
                    first_shot = 1
                else:
                    first_shot = 0
            
            flag = 0
        
        window.blit(upGoalr, (1166,299))
        window.blit(upGoal, (218, 299))
        window.blit(shadow, (5, -45))    
    pygame.display.update()
    clock.tick(playground.dt)

    pass
