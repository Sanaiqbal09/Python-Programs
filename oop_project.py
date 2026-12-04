class driver:
    def __init__(self,name,vehicle,location):
        self.name = name
        self.vehicle = vehicle
        self.location = location
        
    def show_details(self):
        print("Driver: ",self.name)
        print("Vehicle: ",self.vehicle)
        print("Location: ",self.location)
        
    def accept_ride(self):
        print(self.name,"Accepted the ride!")
        
driver1 = driver("Rahul","Swift","Kozhikode")
driver2 = driver("Arun","Dzire","Kannur")

driver1.show_details()
driver1.accept_ride()

print()

driver2.show_details()
driver2.accept_ride()
        