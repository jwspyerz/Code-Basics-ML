# Practice 1
class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

    def __str__(self):
        return f"{self.w}x{self.h}"

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side,side)

class MyData:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def __len__(self):
        return len(self.a)
    def __getitem__(self,k):
        return self.a[k], self.b[k]


r = Rectangle(3, 4)
print(r.area(), r, sep=", ")

sq = Square(5)
print(sq.area(), sq, sep=", ")

jw = MyData([1,2,3,4,5],[2,8,6,4,1])
print(len(jw), jw[3], sep=" and ")  
for x, y in jw:
    print(x, y)
print(jw[0])
print(jw[-1])
print(len(jw) * 2)

# Practice 2
xs = [1, 2, 3, 4]
print([x ** 2 for x in xs if x % 2 == 1])

for i, (x,y) in enumerate(jw):
    print(i, (x,y))

def total(*args):
    return sum(args)
argssss = total(*[1,2,3])
print(argssss)
