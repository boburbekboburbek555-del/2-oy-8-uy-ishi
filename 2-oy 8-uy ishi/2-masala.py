notebook_price = int(input("Daftar narxi: "))
notebook_count = int(input("Daftarlar soni: "))
pen_price = int(input("Ruchka narxi: "))
pen_count = int(input("Ruchkalar soni: "))

notebook_total = notebook_price * notebook_count
pen_total = pen_price * pen_count

print(f"Daftarlar umumiy narxi: {notebook_total} so'm")
print(f"Ruchkalar umumiy narxi: {pen_total} so'm")
