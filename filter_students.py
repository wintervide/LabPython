
students = [
    {"name": "Аня", "avg": 4.5},
    {"name": "Иван", "avg": 3.2},
    {"name": "Мария", "avg": 4.8},
    {"name": "Пётр", "avg": 2.9},
]


def filter_students(students, min_avg):
    result = []
    for student in students:
        if student["avg"] > min_avg:
            result.append(student["name"])
    return result


min_avg = float(input("Введите минимальный средний балл: "))


top_students = filter_students(students, min_avg)
print("Студенты с баллом выше", min_avg, ":", top_students)
