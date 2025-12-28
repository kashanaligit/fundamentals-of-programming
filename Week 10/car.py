class Car:
    def __init__(self, car_id, name, price, status):
        self.car_id = car_id
        self.name = name
        self.price = price
        self.status = status

    def introduce(self):
        print(f"Car ID: {self.car_id}")
        print(f"Car name: {self.name}")
        print(f"Price: {self.price} euros")
        print(f"Status: {self.status}\n")  

    def mark_as_sold(self):
        self.status = "sold"
