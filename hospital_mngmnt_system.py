'''
from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self,person_ID,name,age,contact_number):
        self.person_ID = person_ID
        self.name = name
        self.age = age
        self.__contact_number = contact_number
        
    @abstractmethod
    def calculate_bill(self):
        pass
       
    def get_method(self):
        return self.__contact_number
    
    def set_method(self,contact_number):
        self.__contact_number = contact_number
        
    def display_details(self):
        print("Person_ID: ",self.person_ID)
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Contact_number: ",self.__contact_number)
    
class Doctor(Person):
    def __init__(self, person_ID, name, age, contact_number,specialization):
        super().__init__(person_ID, name, age, contact_number)
        self.specialization = specialization
        
        
    def display_role(self):
        print("Role: Doctor")
        
    def calculate_bill(self):
        return 0
    
class Patient(Person):
    def __init__(self, person_ID, name, age, contact_number,treatment_charge):
        super().__init__(person_ID, name, age, contact_number)
        self.treatment_charge = treatment_charge
        
    def display_role(self):
        print("Role: Patient")
        
    def calculate_bill(self):
        return self.treatment_charge
    
    
doctor = Doctor(101,"Hamna",26,9483723992,"Cardiology")
patient = Patient(301,"Zamil",30,8845336772,2000)

print("DOCTOR DETAILS")
doctor.display_details()
doctor.display_role()
print("Bill: ",doctor.calculate_bill())

print("---------------------------------------")

print("PATIENT DETAILS")
patient.display_details()
patient.display_role()
print("Bill: ",patient.calculate_bill())

patient.set_method("9999999999")
print("Updated Patient Contact number: ",patient.get_method())
        
'''

from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self,person_id,name,age,contact_number):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.__contact_number = contact_number
        
    def get_method(self):
        return self.__contact_number
    
    def set_method(self,contact_number):
        self.__contact_number = contact_number
        
    def display_details(self):
        print("ID: ",self.person_id)
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Contact: ",self.__contact_number)
        
    @abstractmethod
    def display_role(self):
        pass
    
    @abstractmethod
    def calculate_bill(self):
        pass
    
class Doctor(Person):
    def __init__(self, person_id, name, age, contact_number,specialization,fee):
        super().__init__(person_id, name, age, contact_number)
        self.specialization = specialization
        self.fee = fee
        
        
    def display_role(self):
        print("Role: Doctor")
        
    def calculate_bill(self):
        print("Consultation fee:",self.fee)
        
class Patient(Person):
    def __init__(self, person_id, name, age, contact_number,disease,treatment_amount):
        super().__init__(person_id, name, age, contact_number)
        self.disease = disease
        self.treatment_amount = treatment_amount
        
        
    def display_role(self):
        print("Role: Patient")
        
    def calculate_bill(self):
        print("Treatment Amount: ",self.treatment_amount)
        
        
print("-----DOCTOR DETAILS------")

d_id = int(input("Enter Doctor ID: "))
d_name = input("Enter Doctor Name: ")
d_age = int(input("Enter Doctor Age: "))
d_contact = input("Enter Doctor Contact: ")
d_specialization = input("Enter Specialization: ")
d_fee = float(input("Enter Consultation Fee: "))

doctor = Doctor(d_id,d_name,d_age,d_contact,d_specialization,d_fee)    


print("-----PATIENT DETAILS-----")

p_id = int(input("Enter Patient ID: "))
p_name = input("Enter Patient Name: ")
p_age = int(input("Enter Patient Age: "))
p_contact = input("Enter Patient Contact: ")
p_disease = input("Enter Disease: ")
p_amount = float(input("Enter Treatment Amount: "))

patient = Patient(p_id,p_name,p_age,p_contact,p_disease,p_amount)

# DISPLAY DOCTOR DETAILS
print("\n===== DOCTOR INFORMATION =====")

doctor.display_role()
doctor.display_details()
print("Specialization:", doctor.specialization)
doctor.calculate_bill()


# DISPLAY PATIENT DETAILS
print("\n===== PATIENT INFORMATION =====")

patient.display_role()
patient.display_details()
print("Disease:", patient.disease)
patient.calculate_bill()

# UPDATE CONTACT NUMBER
print("\n----- UPDATE PATIENT CONTACT -----")

new_contact = input("Enter New Contact Number: ")
patient.set_method(new_contact)

print("Updated Contact:", patient.get_method())
