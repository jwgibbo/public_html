#triangle.py

class Triangle:
    def __init__(self, base, height):
        print('init called')
        self.base = base
        self.height = height

    def area(self):
        result = (1/2)*self.base*self.height
        return result

    def __str__(self):
        output_str = f'Triangle with base = {self.base}'
        output_str += f' and height = {self.height}'
        return output_str

    def __repr__(self):
        output_str = f'Triangle({self.base},{self.height})'
        return output_str
        
    def __lt__(self, other):
        print('Triangle lt called')
        if self.area() < other.area():
            return True
        else:
            return False

    def __eq__(self, other):
        if self.area() == other.area():
            return True
        else:
            return False
