G = 6.67430e-11
c = 299792458

print ("---Schwarzschildradius Calculator---")

try: 
    mass = float(input("Mass in kg:"))
    radius = (2 * G * mass) / (c ** 2)
    print(f"The Schwarzschild radius is: {radius} meters")
    
except ValueError:
    print("Please enter a valid number.")
    
    
