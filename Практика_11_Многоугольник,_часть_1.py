"""
Практика №11 по дисциплине "Искусство программирования на пайтоне"

ТЕМА: КЛАСС "МНОГОУГОЛЬНИК"

Часть 1

Преподаватель Павел Вадимович Добряк
Для распространения среди студентов ИРИТ-РтФ.
В Интернет в свободный доступ не выкладывать!

Задача.
1) Написать класс "многоугольник" - наследник list,
использующий классы "точка" и "отрезок" из лекции 8,
вычисляющий периметр и площадь. Площадь вычисляется методом шнурования (Гаусса)
2) Написать свойство sides, возвращающий список сторон - экземпляров класса "отрезок",
переделать метод вычисления периметра с использованием sides.
3) Сделать возможность обращения к вершинам не только через индекс (порядковый номер) p[0], p[1], p[2] ...
но и p.A, p.B, p.C ... . Для этого перегрузить оператор "." - __getitem__ и __setitem__

Создадим класс-многоугольник с любым количеством вершин как наследник класса "список".
Создадим вычисляемые свойства периметра и площади.
Площадь будем вычислять методом шнурования (Гаусса).
"""
"""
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
    @property
    def perim(self):
        return sum(dist(self[i],self[i-1]) for i in range(len(self)))
    @property
    def area(self):
        return 0.5*abs(sum(self[i].x*self[i-1].y-self[i].y*self[i-1].x for i in range(len(self))))
            
ABC=polygon([point(0,0),point(4,0),point(0,3)])
print(ABC)
print(ABC.perim)
print(ABC.area)
"""
"""
Обратите внимание, что площадь и периметр мы вычисляем в одну строку,
при этом список изящно закольцовывается за счет пары self[i],self[i-1] = self[0],self[-1]

Сделаем вычисляемое свойство "список сторон" sides.
Переделаем вычисление периметра
"""
"""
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
    @property
    def sides(self):
        return [section(self[i],self[i-1]) for i in range(len(self))]
    @property
    def perim(self):
        return sum(s.length for s in self.sides)
    @property
    def area(self):
        return 0.5*abs(sum(self[i].x*self[i-1].y-self[i].y*self[i-1].x for i in range(len(self))))
    
            
ABC=polygon([point(0,0),point(4,0),point(0,3)])
print(ABC)
print(ABC.perim)
print(ABC.area)
print(ABC.sides)
"""
"""
Сделаем возможность обращения к вершинам не по индексу f[0],f[1],f[2], а через буквы латинского алфавита f.A, f.B, f.C
И аналогично к сторонам f.AB, f.BC, f.CA
"""
"""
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
    def __getattr__(self,attr):
        if attr in self.__dict__:
            return self.__dict__[attr]
        else:
            if len(attr)==1:
                return self[polygon.alph.index(attr)]
            elif len(attr)==2:
                return section(self[polygon.alph.index(attr[0])],self[polygon.alph.index(attr[1])])
            
f=polygon([point(0,0),point(4,0),point(0,3)])
print(f)
print(f.perim)
print(f.area)
print(f.sides)
print(f.A)
print(f.B)
print(f.C)
print(f.AB)
print(f.BC)
print(f.CA)
"""
"""
По аналогии с __getattr__ напишем __setattr__ для изменения вершин и сторон многоугольника:
"""
"""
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
"""
