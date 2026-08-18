def get_ball():
    while True:
        ball = int(input("Ball: "))

        if ball >= 0 and ball <= 100:
            return ball

        print("Ball 0-100 orasida bo‘lishi kerak!")
        print("Qayta kiriting:")


def get_grade(ball):
    if ball >= 90 and ball <= 100:
        return "A"
    elif ball >= 80 and ball <= 89:
        return "B"
    elif ball >= 70 and ball <= 79:
        return "C"
    elif ball >= 60 and ball <= 69:
        return "D"
    elif ball >= 0 and ball <= 59:
        return "F"


def show_student(student):
    print(student["ism"], student["ball"], student["grade"])


students = []

for i in range(5):
    print()
    print(f"{i + 1}-o‘quvchi")

    ism = input("Ism: ")
    yosh = int(input("Yoshi: "))

    ball = get_ball()
    grade = get_grade(ball)

    student = {
        "ism": ism,
        "yosh": yosh,
        "ball": ball,
        "grade": grade
    }

    students.append(student)


print()
print("===== NATIJA =====")

for student in students:
    show_student(student)


# Eng yuqori va eng past ballni topish
eng_yuqori = students[0]
eng_past = students[0]

for student in students:
    if student["ball"] > eng_yuqori["ball"]:
        eng_yuqori = student

    if student["ball"] < eng_past["ball"]:
        eng_past = student


print()
print(f"Eng yuqori ball: {eng_yuqori['ism']} - {eng_yuqori['ball']}")
print(f"Eng past ball: {eng_past['ism']} - {eng_past['ball']}")


# Baholar sonini hisoblash
a_soni = 0
b_soni = 0
c_soni = 0
d_soni = 0
f_soni = 0

for student in students:
    if student["grade"] == "A":
        a_soni += 1
    elif student["grade"] == "B":
        b_soni += 1
    elif student["grade"] == "C":
        c_soni += 1
    elif student["grade"] == "D":
        d_soni += 1
    elif student["grade"] == "F":
        f_soni += 1


print(f"A olganlar: {a_soni}")
print(f"B olganlar: {b_soni}")
print(f"C olganlar: {c_soni}")
print(f"D olganlar: {d_soni}")
print(f"F olganlar: {f_soni}")