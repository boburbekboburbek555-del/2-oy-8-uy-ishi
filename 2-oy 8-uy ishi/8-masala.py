computer_name = input("Kompyuter nomi: ")
ram = int(input("RAM hajmi (GB): "))
ssd = int(input("SSD hajmi (GB): "))
cpu_frequency = float(input("Protsessor chastotasi (GHz): "))

print(f"Kompyuter nomi: {computer_name}")
print(f"RAM: {ram} GB")
print(f"SSD: {ssd} GB")
print(f"Protsessor: {cpu_frequency} GHz")

print(f"Kompyuter nomi turi: {type(computer_name)}")
print(f"RAM turi: {type(ram)}")
print(f"SSD turi: {type(ssd)}")
print(f"Protsessor chastotasi turi: {type(cpu_frequency)}")
