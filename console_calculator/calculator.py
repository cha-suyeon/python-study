class Calculator:
	def __init__(self):
		self.history = []

	def add(self, num1, num2):
		result = num1 + num2
		self.history.append(result)
		return result

	def sub(self, num1, num2):
		result = num1 - num2
		self.history.append(result)
		return result

	def mul(self, num1, num2):
		result = num1 * num2
		self.history.append(result)
		return result

	def div(self, num1, num2):
		result = num1 / num2
		self.history.append(result)
		return result

	def show_history(self):
		print(self.history)
