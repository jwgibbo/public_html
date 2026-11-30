#main.py

from triangle import Triangle

def main():
    my_tri = Triangle(5, 8)
    your_tri = Triangle(5, 8)

    print(my_tri.area())
    print(your_tri.area())

    print(my_tri)
    print(your_tri)

    triangle_list = [my_tri, your_tri]
    print(triangle_list)

main()
