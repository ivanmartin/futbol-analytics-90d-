import random
"""Lista de colores, usa random.choice(lista) para simular cuantas veces se escoge cada color"""

i = 0
num_red = 0
num_orange = 0
num_yellow = 0
num_green = 0

colors = ["red", "orange", "yellow", "green", "blue"]

while i < 100:
    
    color = random.choice(colors)
    if color == "red":
        num_red += 1
        i += 1
        continue
    elif color == "orange":
        num_orange += 1
        i += 1
        continue
    elif color == "yellow":
        i += 1
        num_yellow += 1
        continue
    num_green += 1
    i += 1
    
print(f"Se han escogido {num_red} color rojo, ")
print(f"{num_orange} color naranja, ") 
print(f"{num_yellow} color amarillo y {num_green} color verde")
print("Last color: " + color + "!")