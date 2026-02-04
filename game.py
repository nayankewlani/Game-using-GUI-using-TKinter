import random
class Weapon:
    def __init__(self,name,power):
        self.name=name
        self.power=power
    def get_power(self):
        return self.power
class Monster:
    def __init__(self,name,heath,wname,power):
        self.name=name
        self.health=heath
        self.weapon=Weapon(wname,power)

    def is_alive(self):
        return self.health>0

    def get_health(self):
        return self.health

    def take_damage(self,damage):

        self.health-=damage
        if self.health<0:
            self.health=0

    def attack(self,other):

        damage=random.randint(0,self.weapon.get_power())
        other.take_damage(damage)
        return damage