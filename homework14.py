names = ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Ann"]
scores = [90, 55, 70, 85, 40, 100, 65]


students = [{"name": name, "score": score} for name, score in zip(names, scores)]

print("Список студентів:")
print(students)

print("\nНумерований список")

for i, (name, score) in enumerate(zip(names, scores), start=1):
    print(f"{i}. {name}, оцінка {score}")

print("\nПошук студента")

search_name = input("Введіть ім’я студента: ")

if search_name in names:
    print(f"Студент знайдений! Індекс: {names.index(search_name)}")
else:
    print("Not found")