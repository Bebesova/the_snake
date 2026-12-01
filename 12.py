import math
class point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def input(self):
        s=input().split()
        self.x=float(s[0])
        self.y=float(s[1])
        return self
    def __repr__(self):
        return "("+str(self.x)+","+str(self.y)+")"

def dist(A,B):
    return ((A.x-B.x)**2+(A.y-B.y)**2)**0.5

class section:
    
    def __init__(self,A=None,B=None):
        if A==None:
            self.A=point()
        else:
            self.A=A
        if B==None:
            self.B=point()
        else:
            self.B=B    
    def input(self):
        self.A.input()
        self.B.input()
        return self
    def __repr__(self):
        return "["+str(self.A)+","+str(self.B)+"]"
    @property
    def length(self):
        return dist(self.A,self.B)

class polygon(list):
    alph="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    @property
    def sides(self):
        return [section(self[i],self[i-1]) for i in range(len(self))]
    @property
    def perim(self):
        return sum(s.length for s in self.sides)
    @property
    def area(self):
        return 0.5*abs(sum(self[i].x*self[i-1].y-self[i].y*self[i-1].x for i in range(len(self))))
    
    @property
    def corners(self):
        return len(self)
    
    def angle(self, a, b, c):
        A, B, C  = self[a], self[b],self[c]
        v1 = (A.x - B.x,A.y - B.y )
        v2 = (C.x - B.x,C.y - B.y )
        cos = (v1[0]*v2[0] +v1[1]*v2[1]/ math.hypot(*v1)* math.hypot(*v2))
        return math.degrees(math(-1, min(1, cos)))
    
    
    def angle_of(self, f, name):
        P = self[polygon.alph.index(name)]
        return math.degrees(math.atan2(P.x, P.y))
    
    def __getattr__(self,attr):
        if attr in self.__dict__:
            return self.__dict__[attr]
        else:
            if len(attr)==1:
                return self[polygon.alph.index(attr)]
            elif len(attr)==2:
                return section(self[polygon.alph.index(attr[0])],self[polygon.alph.index(attr[1])])
    def __setattr__(self,attr,val):
        if attr in self.__dict__:
            self.__dict__[attr]=val
        else:
            if len(attr)==1:
                self[polygon.alph.index(attr)]=val
            elif len(attr)==2:
                self[polygon.alph.index(attr[0])]=val.A
                self[polygon.alph.index(attr[1])]=val.B
            
f=polygon([point(0,0),point(4,0),point(0,3)])
print(f)
f.B=point(44,0)
print(f)
f.BC=section(point(40,0),point(0,30))
print(f)
print(f'Все углы {f.corners}')
f.angle('a','b','c')