import tkinter as tk
import random
import math

root = tk.Tk()
root.title("Tableau de bord automobile")
root.geometry("1000x700")
root.configure(bg="#111111")  # fond sombre

canvas = tk.Canvas(root, width=1000, height=700, bg="#111111", highlightthickness=0)
canvas.pack()

def draw_gauge(canvas, x, y, r, value, max_value, label, color, zones=None):
    # Cercle extérieur
    canvas.create_oval(x-r, y-r, x+r, y+r, outline="#555555", width=4)

    # Graduations
    for i in range(0, max_value+1, int(max_value/10)):
        angle = 225 - (270 * i / max_value)
        rad = math.radians(angle)
        x1 = x + r * 0.85 * math.cos(rad)
        y1 = y - r * 0.85 * math.sin(rad)
        x2 = x + r * math.cos(rad)
        y2 = y - r * math.sin(rad)
        canvas.create_line(x1, y1, x2, y2, fill="#AAAAAA", width=2)
        tx = x + r * 1.15 * math.cos(rad)
        ty = y - r * 1.15 * math.sin(rad)
        canvas.create_text(tx, ty, text=str(i), fill="white", font=("Arial", 9, "bold"))

    # Zones colorées
    if zones:
        for zone in zones:
            start, end, zone_color = zone
            for i in range(start, end, int(max_value/50)):
                angle = 225 - (270 * i / max_value)
                rad = math.radians(angle)
                x1 = x + r * 0.95 * math.cos(rad)
                y1 = y - r * 0.95 * math.sin(rad)
                x2 = x + r * math.cos(rad)
                y2 = y - r * math.sin(rad)
                canvas.create_line(x1, y1, x2, y2, fill=zone_color, width=3)

    # Aiguille
    angle = 225 - (270 * value / max_value)
    rad = math.radians(angle)
    x2 = x + r * 0.8 * math.cos(rad)
    y2 = y - r * 0.8 * math.sin(rad)
    canvas.create_line(x, y, x2, y2, fill=color, width=5)

    # Affichage numérique central
    canvas.create_text(x, y, text=str(value), fill=color, font=("Arial", 22, "bold"))

    # Label en dessous
    canvas.create_text(x, y+r+40, text=f"{label}", fill="white", font=("Arial", 13, "bold"))

def update_dashboard():
    canvas.delete("all")

    # Données simulées
    speed = random.randint(0, 200)
    rpm = random.randint(700, 8000)
    fuel = random.randint(0, 100)
    temp = random.randint(60, 120)

    # Jauges claires et modernes
    draw_gauge(canvas, 300, 250, 140, speed, 200, "Vitesse km/h", "#FF3333",
               zones=[(0, 120, "green"), (120, 160, "orange"), (160, 200, "red")])
    draw_gauge(canvas, 700, 250, 140, rpm, 8000, "RPM", "#FFD700",
               zones=[(700, 4000, "green"), (4000, 6000, "orange"), (6000, 8000, "red")])
    draw_gauge(canvas, 300, 520, 110, fuel, 100, "Carburant %", "#33FF33",
               zones=[(0, 20, "red"), (20, 50, "orange"), (50, 100, "green")])
    draw_gauge(canvas, 700, 520, 110, temp, 120, "Temp °C", "#3399FF",
               zones=[(60, 90, "green"), (90, 110, "orange"), (110, 120, "red")])

    root.after(1000, update_dashboard)

update_dashboard()
root.mainloop()
