#main.py

from triangle import Triangle

def main():
    my_tri = Triangle(10, 20) #calls init
    your_tri = Triangle(20, 10)#calls init

    print(my_tri)

    triangle_list = [my_tri, your_tri]
    print(triangle_list)
    
    if my_tri < your_tri:
        print('my_tri is smaller')
    else:
        print('my_tri is NOT smaller')


    if my_tri == your_tri:
        print('same')
    else:
        print('not same')
main()
