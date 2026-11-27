import importlib.util

if importlib.util.find_spec("matplotlib") is not None:
    plt = __import__("matplotlib.pyplot", fromlist=["pyplot"])
else:
    plt = None

G = 6.67430e-11
c = 299792458

print("--- Schwarzschild Radius Calculator ---")

while True:
    try:
        eingabe = input("\nEnter the mass of the black hole in kilograms (or type 'q' to quit): ")
        if eingabe.lower() == 'q':
            print("Calculator closed.")
            break

        mass = float(eingabe)
        if mass <= 0:
            print("Mass must be greater than zero.")
            continue

        radius = (2 * G * mass) / (c ** 2)
        print(f"The Schwarzschild radius is: {radius:.6e} meters")

        if radius < 1e-3:
            print("This is a very small black hole.")
        elif radius < 1e7:
            print("This is a stellar-mass black hole.")
        else:
            print("This is a supermassive black hole.")


        fig, ax = plt.subplots()
        
        black_hole = plt.Circle((0, 0), radius, color='black', label='Event Horizon')
       
        ax.add_patch(black_hole)
        limit = radius * 2.5
        ax.set_xlim(-limit, limit)
        ax.set_ylim(-limit, limit)
        ax.set_aspect('equal')
        plt.title(f"Schwarzschild Radius: {radius:.2e} m")
        plt.grid(True)
        plt.show()

    except ValueError:
        print("Please enter a valid number.")
