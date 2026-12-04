'''
class restaurant:
    def __init__(self,name,dish,location):
        self.name=name
        self.dish=dish
        self.location=location
        
    def show_details(self):
        print("Restaurant: ",self.name)
        print("Special Dish: ",self.dish)
        print("Location: ",self.location)
    
    def serve_food(self):
        print(self.name,"is serving",self.dish)
        
    def open_restaurant(self):
        print(self.name,"is now open!")
        
    def close_restaurant(self):
        print(self.name,"is now closed!")
        
        
restaurant1 = restaurant("Paragon","Biriyani","Kozhikode")
restaurant2 = restaurant("Hotel Sagar","Parotta","Kannur")

restaurant1.show_details()
restaurant1.open_restaurant()
restaurant1.serve_food()
restaurant1.close_restaurant()

print()

restaurant2.show_details()
restaurant2.open_restaurant()
restaurant2.serve_food()
restaurant2.close_restaurant()

'''


class dragon:
    def __init__(self,name,favorite_treasure,fire_level):
        self.name = name
        self.favorite_treasure = favorite_treasure
        self.fire_level = fire_level
        
    def show_details(self):
        print("Dragon: ",self.name)
        print("Favorite Treasure: ",self.favorite_treasure)
        print("Fire Level: ",self.fire_level)
        
    def breathe_fire(self):
        if self.fire_level > 50:
            print(self.name, "breathed a huge fire and burned the whole forest!")
        elif self.fire_level > 10:
            print(self.name, "breathed fire and toasted a piece of bread.")
        else:
            print(self.name, "tried to breathe fire but only blew a tiny puff of smoke. Cough!")
        
    def guard_treasure(self):
        print(self.name,"is guarding",self.favorite_treasure)
        
    def fly(self):
        if self.fire_level > 50:
            print(self.name, "flew above the clouds like a boss.")
        else:
            print(self.name, "tried to fly but got tired after 2 minutes.")
        
    def scare_knight(self):
        if self.fire_level > 50:
            print(self.name, "roared, and the knight ran away screaming.")
        else:
            print(self.name, "roared, and the knight asked for a selfie.")

        
dragon1=dragon("Smaug Jr","Gold Coins",90)
dragon2=dragon("Fluffy","Pizza",5)

dragon1.show_details()
dragon1.breathe_fire()
dragon1.guard_treasure()
dragon1.fly()
dragon1.scare_knight()

print()  

dragon2.show_details()
dragon2.breathe_fire()
dragon2.guard_treasure()
dragon2.fly()
dragon2.scare_knight()