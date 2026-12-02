meal_name = input("Taom nomi: ")
meal_price = int(input("Taom narxi: "))
drink_name = input("Ichimlik nomi: ")
drink_price = int(input("Ichimlik narxi: "))

total = meal_price + drink_price

print("========== BUYURTMA ==========")
print(f"Taom: {meal_name}")
print(f"Narxi: {meal_price} so'm")
print()
print(f"Ichimlik: {drink_name}")
print(f"Narxi: {drink_price} so'm")
print()
print(f"Jami: {total} so'm")
print("==============================")
