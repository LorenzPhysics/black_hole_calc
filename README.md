# 🕳️ Schwarzschild Radius Calculator & Visualizer

An interactive command-line tool and visual simulator built in Python to calculate the **Schwarzschild radius (event horizon)** for any given mass and render a scaled 2D cross-section.

---

## 🔬 Physics & Features
* **Event Horizon Calculation:** Computes $R_s = \frac{2GM}{c^2}$ for planetary, stellar, and supermassive masses.
* **Dynamic Unit Scaling:** Automatically converts the output and plot axes into millimeters (`mm`), meters (`m`), kilometers (`km`), or **Solar Radii** for clean readability.
* **Mass Classification:** Categorizes black holes into micro/planetary, stellar-mass, and supermassive regimes.
* **2D Cross-Section Visualization:** Uses `matplotlib` to generate a proportional 2D plot of the event horizon.
* **Robust Input Handling:** Continuous calculation loop with `try/except` validation against invalid or non-positive inputs.

---

## 🛠️ Tech Stack
* **Language:** Python 3
* **Libraries:** `math`, `matplotlib`

---

## 🚀 How to Run
1. Install `matplotlib` if not already installed:
   ```bash
   pip install matplotlib
   ```
2. Run the script in your terminal or IDE (such as VS Code):
   ```bash
   python black_hole_calc.py
   ```
3. Enter any mass in kilograms (e.g., `5.97e24` for Earth, `1.989e30` for the Sun, or `8.54e36` for Sagittarius A*) or type `q` to quit.
