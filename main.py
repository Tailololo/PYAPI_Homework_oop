class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return "Ошибка: можно оценивать только лекторов"
        if course not in self.courses_in_progress:
            return "Ошибка: студент не изучает данный курс"
        if course not in lecturer.courses_attached:
            return "Ошибка: лектор не закреплен за данным курсом"
        if not (1 <= grade <= 10):
            return "Ошибка: оценка должна быть от 1 до 10"

        if course not in lecturer.grades:
            lecturer.grades[course] = []
        lecturer.grades[course].append(grade)
        return None

    def _get_average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg_grade = self._get_average_grade()
        courses_in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет курсов'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'Нет курсов'

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._get_average_grade() < other._get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._get_average_grade() <= other._get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._get_average_grade() == other._get_average_grade()


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _get_average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg_grade = self._get_average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade:.1f}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._get_average_grade() < other._get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._get_average_grade() <= other._get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._get_average_grade() == other._get_average_grade()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if course not in self.courses_attached:
            return "Ошибка: ревьюер не закреплен за данным курсом"
        if course not in student.courses_in_progress:
            return "Ошибка: студент не изучает данный курс"

        if course not in student.grades:
            student.grades[course] = []
        student.grades[course].append(grade)
        return None


# Функции для подсчета средних оценок
def calculate_average_hw_grade(students, course):
    """Подсчет средней оценки за домашние задания по всем студентам в рамках конкретного курса"""
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])

    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


def calculate_average_lecture_grade(lecturers, course):
    """Подсчет средней оценки за лекции всех лекторов в рамках курса"""
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])

    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


# ДЕМОНСТРАЦИЯ РАБОТЫ ВСЕГО ФУНКЦИОНАЛА
print("=" * 50)
print("ДЕМОНСТРАЦИЯ РАБОТЫ СИСТЕМЫ")
print("=" * 50)

# Задание 1: Наследование
print("\n1. ПРОВЕРКА НАСЛЕДОВАНИЯ")
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)  # []
print(reviewer.courses_attached)  # []

# Задание 2: Взаимодействие классов
print("\n2. ВЗАИМОДЕЙСТВИЕ КЛАССОВ")
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка
print(lecturer.grades)  # {'Python': [7]}

# Задание 3: Полиморфизм и магические методы
print("\n3. ПОЛИМОРФИЗМ И МАГИЧЕСКИЕ МЕТОДЫ")

# Создаем дополнительные экземпляры для демонстрации
lecturer1 = Lecturer('Some', 'Buddy')
lecturer1.grades = {'Python': [9, 10, 9]}

reviewer1 = Reviewer('Some', 'Buddy')

student1 = Student('Ruoy', 'Eman', 'M')
student1.courses_in_progress = ['Python', 'Git']
student1.finished_courses = ['Введение в программирование']
student1.grades = {'Python': [9, 10, 9]}

print("РЕВЬЮЕР:")
print(reviewer1)
print("\nЛЕКТОР:")
print(lecturer1)
print("\nСТУДЕНТ:")
print(student1)

# Сравнение
lecturer2 = Lecturer('Другой', 'Лектор')
lecturer2.grades = {'Python': [8, 7, 9]}
student2 = Student('Другой', 'Студент', 'М')
student2.grades = {'Python': [7, 8, 6]}

print(f"\nСравнение лекторов: {lecturer1 > lecturer2}")
print(f"Сравнение студентов: {student1 > student2}")

# Задание 4: Полевые испытания
print("\n4. ПОЛЕВЫЕ ИСПЫТАНИЯ")

# Создаем по 2 экземпляра каждого класса
reviewer1 = Reviewer('Алексей', 'Петров')
reviewer2 = Reviewer('Мария', 'Сидорова')

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Елена', 'Кузнецова')

student1 = Student('Ольга', 'Алёхина', 'Ж')
student2 = Student('Дмитрий', 'Смирнов', 'М')

# Настраиваем курсы
reviewer1.courses_attached = ['Python', 'Git']
reviewer2.courses_attached = ['Java', 'Python']
lecturer1.courses_attached = ['Python', 'Git']
lecturer2.courses_attached = ['Java', 'Python']
student1.courses_in_progress = ['Python', 'Git']
student2.courses_in_progress = ['Java', 'Python']

# Вызываем методы
print("\nОЦЕНКА ДОМАШНИХ РАБОТ:")
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Python', 8)
reviewer1.rate_hw(student1, 'Git', 7)
reviewer2.rate_hw(student2, 'Java', 10)
reviewer2.rate_hw(student2, 'Python', 9)

print("\nОЦЕНКА ЛЕКЦИЙ:")
student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer1, 'Python', 8)
student1.rate_lecture(lecturer1, 'Git', 10)
student2.rate_lecture(lecturer2, 'Java', 9)
student2.rate_lecture(lecturer2, 'Python', 8)

# Выводим информацию
print("\nИНФОРМАЦИЯ ОБ ОБЪЕКТАХ:")
print("Лектор 1:", lecturer1)
print("Лектор 2:", lecturer2)
print("Студент 1:", student1)
print("Студент 2:", student2)

# Сравнение
print(f"\nСРАВНЕНИЕ:")
print(f"Лектор1 > Лектор2: {lecturer1 > lecturer2}")
print(f"Студент1 > Студент2: {student1 > student2}")

# Используем функции для подсчета средних оценок
print("\nСРЕДНИЕ ОЦЕНКИ:")
students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print(f"Средняя за ДЗ по Python: {calculate_average_hw_grade(students, 'Python'):.1f}")
print(f"Средняя за ДЗ по Java: {calculate_average_hw_grade(students, 'Java'):.1f}")
print(f"Средняя за лекции по Python: {calculate_average_lecture_grade(lecturers, 'Python'):.1f}")
print(f"Средняя за лекции по Java: {calculate_average_lecture_grade(lecturers, 'Java'):.1f}")

print("\n" + "=" * 50)
print("ВСЕ ЗАДАНИЯ ВЫПОЛНЕНЫ УСПЕШНО!")
print("=" * 50)