from repository import load_parts
from gui import App

parts = {
"cpu": load_parts("data/cpu.csv", "cpu"),
"gpu": load_parts("data/gpu.csv", "gpu"),
"motherboard": load_parts("data/motherboard.csv", "motherboard"),
"memory": load_parts("data/memory.csv", "memory"),
"ssd": load_parts("data/ssd.csv", "ssd"),
#"psu": load_parts("data/psu.csv", "psu")
}

app = App(parts)
app.mainloop()