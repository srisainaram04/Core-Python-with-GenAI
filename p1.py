# number = int(input("Enter a number: "))
# numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
# window_size = int(input("Enter window size: "))

# if window_size <= 0 or window_size > len(numbers):
# 	print("Invalid window size")
# else:
# 	window_sum = sum(numbers[:window_size])
# 	max_sum = window_sum

# 	for i in range(window_size, len(numbers)):
# 		window_sum += numbers[i] - numbers[i - window_size]
# 		max_sum = max(max_sum, window_sum)

# 	print("Maximum window sum:", max_sum)


Port = int(input("Enter the port number: "))
if port >= 5001 and port <= 5999:
    app = CRM
else:
    app = demoapp
print(f"{app} {port}")