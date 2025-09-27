import tkinter as tk
from tkinter import ttk, messagebox
import math
import random
from rld_mod import rld_format, RLDShape

root = tk.Tk()
root.title("app")
root.geometry("720x520")

state = {"shapes": []}

def draw_shape(shape: RLDShape):
    if shape.kind == "négyzet":
        x0, y0 = shape.x, shape.y
        x1, y1 = shape.x + shape.size, shape.y + shape.size
        canvas.create_rectangle(x0, y0, x1, y1)
    elif shape.kind == "kör":
        r = shape.size // 2
        canvas.create_oval(shape.x - r, shape.y - r, shape.x + r, shape.y + r)
    elif shape.kind == "háromszög":
        h = int(shape.size * math.sqrt(3) / 2)
        p1 = (shape.x, shape.y - h // 2)
        p2 = (shape.x - shape.size // 2, shape.y + h // 2)
        p3 = (shape.x + shape.size // 2, shape.y + h // 2)
        canvas.create_polygon([p1, p2, p3], fill="", outline="black")
    label_status.config(text=rld_format(f"Rajzolva: {shape.kind} ({shape.x},{shape.y}) s={shape.size}"))
    state["shapes"].append(shape)

def on_draw():
    try:
        kind = combo_shape.get()
        x = int(entry_x.get())
        y = int(entry_y.get())
        size = int(entry_size.get())
        if kind not in ["négyzet", "kör", "háromszög"]:
            messagebox.showerror("Hiba", "Ismeretlen alakzat")
            return
        if size <= 0:
            messagebox.showerror("Hiba", "A méret legyen pozitív")
            return
        draw_shape(RLDShape(kind=kind, x=x, y=y, size=size))
    except ValueError:
        messagebox.showerror("Hiba", "Számokat adj meg x, y, méret mezőkben")

def on_clear():
    canvas.delete("all")
    state["shapes"].clear()
    label_status.config(text=rld_format("Törölve"))

def on_canvas_click(event):
    kind = random.choice(["négyzet", "kör", "háromszög"])
    size = random.randint(30, 120)
    draw_shape(RLDShape(kind=kind, x=event.x, y=event.y, size=size))

def on_key(event):
    k = event.keysym.lower()
    if k == "c":
        on_clear()
    elif k == "r":
        kind = random.choice(["négyzet", "kör", "háromszög"])
        x = random.randint(40, int(canvas.winfo_width()) - 40)
        y = random.randint(40, int(canvas.winfo_height()) - 40)
        size = random.randint(30, 100)
        draw_shape(RLDShape(kind=kind, x=x, y=y, size=size))
    elif k == "i":
        a = random.random()
        b = random.randint(1, 10)
        c = random.choice(["A", "B", "C"])
        label_status.config(text=rld_format(f"random()={round(a,3)} randint={b} choice={c}"))

frame = ttk.Frame(root, padding=10)
frame.pack(side=tk.TOP, fill=tk.X)

ttk.Label(frame, text="x").grid(row=0, column=0, sticky="w")
entry_x = ttk.Entry(frame, width=8); entry_x.grid(row=0, column=1, padx=4)

ttk.Label(frame, text="y").grid(row=0, column=2, sticky="w")
entry_y = ttk.Entry(frame, width=8); entry_y.grid(row=0, column=3, padx=4)

ttk.Label(frame, text="méret").grid(row=0, column=4, sticky="w")
entry_size = ttk.Entry(frame, width=8); entry_size.grid(row=0, column=5, padx=4)

ttk.Label(frame, text="alakzat").grid(row=0, column=6, sticky="w")
combo_shape = ttk.Combobox(frame, values=["négyzet", "kör", "háromszög"], width=12, state="readonly")
combo_shape.grid(row=0, column=7, padx=4); combo_shape.set("négyzet")

ttk.Button(frame, text="Rajzol", command=on_draw).grid(row=0, column=8, padx=6)
ttk.Button(frame, text="Töröl", command=on_clear).grid(row=0, column=9, padx=6)

canvas = tk.Canvas(root, bg="white")
canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

label_status = ttk.Label(root, text=rld_format("Kész"), anchor="w")
label_status.pack(fill=tk.X, padx=10, pady=(0, 10))

canvas.bind("<Button-1>", on_canvas_click)
root.bind("<Key>", on_key)

root.mainloop()
