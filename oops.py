class father:
    def get_fathers_properties(self):
        print('owns complex in HSR layout')
class child(father):
     def get_child_properties(self):
         print('owns a car')
         
obj_child=child()
obj_child.get_child_properties()
obj_child.get_fathers_properties()


class father:
    def get_fathers_properties(self):
        print('owns complex in HSR layout')
class mother(father):
     def get_mothers_properties(father):
         print('owns villa')
class child(mother):
     def get_child_properties(self):
         print('owns a car')
         
obj_child=child()
obj_child.get_child_properties()
obj_child.get_fathers_properties()
obj_child.get_mothers_properties()


class grandfather:
    def get_grandfathers_properties(self):
        print('owns duplex house')
class father(grandfather):
    def get_fathers_properties(self):
        print('owns complex in HSR layout')
class mother(father):
     def get_mothers_properties(father):
         print('owns villa')
class child(mother):
     def get_child_properties(self):
         print('owns a car')
         
obj_child=child()
obj_child.get_child_properties()
obj_child.get_fathers_properties()
obj_child.get_mothers_properties()
obj_child.get_grandfathers_properties()



class bus:
    def start(self):
        print('vehicle is starting')
class car(bus):
    def stop(self):
        print('vehicle is stopping')
class electricauto(car):
    def charge(self):
        print('it is charging')

e=electricauto()
e.charge()
e.start()
e.stop()


class animal:
    def sound(self):
        print('animal makes a sound')
class cat(animal):
    def sound(self):
        print('cat says meow')
class dog(cat):
    def sound(self):
        print('dog says bow')

a=animal()
c=cat()
d=dog()
a.sound()
c.sound()
d.sound()