#INHERITANCE
class PhoneCheap():
	def __init__(self,name,price):
		self.name = name
		self.price = price

class PhoneExpensive():
	def __init__(self,name,price):
		PhoneCheap.__init__(self,name,price)
	def info(self):
		print(f"{self.name} is price: {self.price} $")

msi = PhoneExpensive("Msi Katana", 1000)
msi.info()
#output is Msi Katana is price 1000 $
	