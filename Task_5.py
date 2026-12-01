

# Task 5: Method Overriding – Vehicle System
# Scenario: A transport application supports different types of vehicles.
# Your Task:
# • Create a parent class Vehicle with a method start().
# • Create child classes Car and Bike.
# • Override start() in both child classes.
# • Create objects of Car and Bike and call start().
# • Observe how the same method name produces different behavior.

#Bonus Challenge: Create a Truck class and override start()


class Vehicle:                                              # Create a parent class Vehicle

    def start (self):                                       # with a method start().
        print("Just 2 vehocles Car & Bike ")

class Car(Vehicle) :                                        # Create child classes Car
    
    def start (self):                                       # • Override start() in both child classes.
        print("Car is starting with a key.")
        print("===================================")

class Bike(Vehicle) :                                        # Create child classes Bike

    def start (self):                                        # • Override start() in both child classes.
        print("Bike is starting with a self-start button.")
        print("===================================")


#Bonus Challenge: Create a Truck class and override start()
class Truck(Vehicle) :                                    

    def start(self):
        print("Truck start with key.")
        print("===================================")

# • Create objects of Car and Bike and call start()
car_1 = Car()
car_1.start()

bike_1 = Bike()
bike_1.start()

#Bonus Challenge: Create a Truck class and override start()
truck_1 = Truck()
truck_1.start()