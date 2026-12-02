student_name = input("O'quvchi ismi: ")
grade1 = float(input("1-fan bahosi: "))
grade2 = float(input("2-fan bahosi: "))
grade3 = float(input("3-fan bahosi: "))

average = (grade1 + grade2 + grade3) / 3

print(f"O'quvchi: {student_name}")
print(f"O'rtacha baho: {average:.2f}")
