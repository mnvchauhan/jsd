class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):        
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):        
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, other):       
        return Point(self.x * other.x, self.y * other.y)

    def __truediv__(self, other):  
        return Point(self.x / other.x, self.y / other.y)

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


p1 = Point(10, 20)
p2 = Point(5, 4)
p3 = Point(10, 20)

print("Add      :", p1 == p3)
print("Subtract :", p1 - p3)
print("Multiply :", p1 * p3)
print("Divide   :", p1 / p3)
