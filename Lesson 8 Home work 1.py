base = int(input("Enter the base number : "))
power = int(input("Enter the power : "))
n = int(input("How many times do you want to calculate (n)? "))

print("\n--- Results ---")


for i in range(1, n + 1):
    
    current_power = power * i
    result = base ** current_power
    

    print(f"{base} to the power of {current_power} is {result}")
