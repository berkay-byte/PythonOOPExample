#POLYMORPHİSM
class Apple():
	def __init__(self,name,calories):
		self.name = name
		self.calories = calories
	def info(self):
		print(f"{self.name} is calorie: {self.calories} $")
class Banana():
	def __init__(self,name,calories):
		self.name = name
		self.calories = calories
	def info(self):
		print(f"{self.name} is calorie: {self.calories} $")
apple = Apple("Green apple",5)
banana = Banana("Plantain banana",25)
fruitInfo = [apple,banana]
for fruit in fruitInfo:
    fruit.info()