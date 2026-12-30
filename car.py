class Car:
    def __init__(self, brand, model, year, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = mileage
        self.service_history = []

    def add_service(self, service_mileage):
        if not self.service_history or service_mileage > self.service_history[-1]:
            self.service_history.append(service_mileage)
        else:
            print("Error: mileage must be greater than the last service")

    def needs_service(self):
        if not self.service_history:
            return True
        return self.mileage - self.service_history[-1] > 10000

    def __str__(self):
        return f"{self.brand} {self.model}, Year: {self.year}, Mileage: {self.mileage} km"

    def __eq__(self, other):
        return self.brand == other.brand and self.model == other.model


car1 = Car("Toyota", "Corolla", 2020, 45000)
car2 = Car("Peugeot", "206", 2018, 60000)

car1.add_service(20000)
car1.add_service(32000)
car1.add_service(30000)

car2.add_service(45000)
car2.add_service(55000)

print(car1)
print(car2)
print("Equal:", car1 == car2)
print("Car 1 needs service:", car1.needs_service())
print("Car 2 needs service:", car2.needs_service())