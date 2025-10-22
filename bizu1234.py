print("Hello from bizunew!")
def celsius_to_fahrenheit(celsius):
    return (celsius * 9.0 / 5.0) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5.0 / 9.0
# Example usage
celsius = float(input("Enter temperature in Celsius: "))    
fahrenheit = celsius_to_fahrenheit(celsius)
print(f"{celsius}°C is {fahrenheit}°F")

fahrenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = fahrenheit_to_celsius(fahrenheit)
print(f"{fahrenheit}°F is {celsius}°C")
