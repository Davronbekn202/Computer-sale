from abc import ABC, abstractmethod

class Norma10(ABC):
    all_pc = []

    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        self.__class__.get_total_computers(self)

    @abstractmethod
    def display_info(self):
        pass

    @classmethod
    def get_total_computers(cls, obj):
        if obj.model not in cls.all_pc:
            cls.all_pc.append(obj.model)
        return cls.all_pc


class Notebook(Norma10):
    def __init__(self, brand, model, year, price, battery_life):
        super().__init__(brand, model, year, price)
        self.battery_life = battery_life

    def display_info(self):
        return f"brand {self.brand}, model {self.model}, year {self.year},price {self.price}, battery {self.battery_life}"


new = Notebook("Apple", "macOS", 2004, 400, '2 year')
new2 = Notebook("Apple", "macOS2", 2006, 700, '5 year')
new3 = Notebook("Apple", "macOS3", 2010, 900, '3 year')

print(new.display_info())
print(new2.display_info())
print(new3.display_info())

print(f"barcha modellar {len(Notebook.all_pc)}")

