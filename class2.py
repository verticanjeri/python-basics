class car:
    def __init__(self,brand,model,year,color):
        self.brand=brand
        self.model=model
        self.year=year
        self.color=color
    def __str__(self):
            return f'{self.brand} {self.model} {self.year} {self.color}'
#object itself
car1=car("bmw",'honda',"NY",'Blue')
car2=car("Tesla",'honda',"NY",'black')
print(car1)
print(car2)
