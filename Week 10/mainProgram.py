from car import Car

car1 = Car(101, "Volkswagen Golf", 25000, "available")
car2 = Car(102, "BMW M3", 60000, "available")

print("Current cars for sale:")
car1.introduce()
car2.introduce()

car_id_to_sell = int(input("Enter the ID of the car you want to mark as sold:\n"))

if car1.car_id == car_id_to_sell:
    car1.mark_as_sold()
elif car2.car_id == car_id_to_sell:
    car2.mark_as_sold()
else:
    print("Car ID not found.")

print("\nUpdated car list:")
car1.introduce()
car2.introduce()
