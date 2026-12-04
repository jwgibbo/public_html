#main.py

from animal import Animal
from dog import Dog

def play_with_animal(some_animal):
    print('Playing with an Animal')
    some_animal.eat()
    some_animal.sleep()

def main():
    my_animal = Animal()
    my_dog = Dog()

    play_with_animal(my_animal)
    play_with_animal(my_dog)


main()
