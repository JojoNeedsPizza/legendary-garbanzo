print("Tippy")

def calctip(total_price, tip_percentage=5):
	total_bill = round(total_price * (1+ 0.01 * tip_percentage))
	print(f"Your total + tip equals to {total_bill}")

calctip(100, 10)