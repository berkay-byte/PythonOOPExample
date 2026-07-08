#ENCAPSULATION
class Car():
	def __init__(self,name,speed):
		self.name = name
		self.__speed = speed
	def changeSpeed(self,speed):
		self.__speed = speed
	def info(self)
		print(f"{self.name} has speed: {self.speed} km/h")

sport = Car("Bugatti", 250)
sport.info()
sport.__speed = 100
sport.info()
#Can't change and Output: Bugatti has speed 250 km/h
sport.changeSpeed(150)
sport.info()
#Change and Output: Bugatti has speed 150 km/h