#dog.py

from animal import Animal

class Dog(Animal):
    def __init__(self, age, bark):
        super().__init__(age) #Animal's init
        print('Dog init called')
        self.bark_type = bark
    
    def eat(self):
        print('Dog eating. Woof.')

    def do_trick(self):
        print('Dog doing amazing trick! Wow!')
