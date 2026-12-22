rangeoops = int(input("Input range: "))

for i in range(rangeoops):
	if i % 20 == 0:
		print("twist it")
	elif i % 15 == 0:
		pass
	elif i % 66 == 0:
		pass
	elif i % 112 == 0:
		print("EMERGENCY!!!")
	elif i % 911 == 0:
		print("Bankruptcy filed :/ ")
	else:
		print("No special event")
print("survived it")