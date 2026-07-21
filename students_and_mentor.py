class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
    
    def rate_lecturer(self, lecturer, course, grade):
        if not 1 <= grade <= 10:
            return 'Ошибка: оценка должна быть от 1 до 10'
        elif not isinstance(lecturer, Lecturer):
            return 'Ошибка: оценку можно поставить только лектору'
        elif course not in lecturer.courses_attached:
            return f'Ошибка: лектор {lecturer.name} не ведёт курс {course}'
        elif course not in self.courses_in_progress and course not in self.finished_courses:
            return f'Ошибка: студент {self.name} не записан на курс {course}'
        elif course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]
        
        return f'Оценка {grade} за курс {course} выставлена лектору {lecturer.name} {lecturer.surname}'
    
    def get_average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return round(sum(all_grades) / len(all_grades), 1)
    
    def __str__(self):
        avg_grade = self.get_average_grade()
        courses_in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет курсов в процессе'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'Нет завершенных курсов'

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")
    
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()
    
    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()
    
    def __ne__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() != other.get_average_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()
    
    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() >= other.get_average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"
        
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
        
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def rate_hw(self, student, course, grade):
        return 'Ошибка: лектор не может выставлять оценки за домашние задания'
    
    def get_average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return round(sum(all_grades) / len(all_grades), 1)
    
    def __str__(self):
        avg_grade = self.get_average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade}")
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()
    
    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()
    
    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() != other.get_average_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()
    
    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() >= other.get_average_grade()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return 'Ошибка: Первый аргумент должен быть экземпляром класса Student'
        elif course not in self.courses_attached:
            return f'Ошибка: Reviewer {self.name} не прикреплен к курсу {course}'
        elif course not in student.courses_in_progress:
            return f'Ошибка: Студент {student.name} не изучает курс {course}'
        elif not 1 <= grade <= 10:
            return 'Ошибка: Оценка должна быть от 1 до 10'
        elif course in student.grades:
            student.grades[course].append(grade)
        else:
            student.grades[course] = [grade]
        
        return f'Оценка {grade} за курс {course} выставлена студенту {student.name} {student.surname}'
    
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"
    
def average_hw_grade(students_list, course_name):
    if not students_list:
        return 0
    
    total_grades = []
    for student in students_list:
        if not isinstance(student, Student):
            continue
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])

    if not total_grades:
        return 0
    
    return round(sum(total_grades) / len(total_grades), 1)

def average_lecture_grade(lecturers_list, course_name):
    if not lecturers_list:
        return 0
    
    total_grades = []
    for lecturer in lecturers_list:
        if not isinstance(lecturer, Lecturer):
            continue
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    
    if not total_grades:
        return 0
    
    return round(sum(total_grades) / len(total_grades), 1)

student1 = Student('Ruoy', 'Eman', 'male')
student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student1.grades = {'Python': [10, 9, 8, 10], 'Git': [9, 10, 9]}

student2 = Student('Anna', 'Smith', 'female')
student2.courses_in_progress += ['Python', 'Java']
student2.finished_courses += ['Основы программирования']
student2.grades = {'Python': [7, 8, 9, 8], 'Java': [6, 7, 8]}

print("\nСтудент 1:")
print(student1)
print("\nСтудент 2:")
print(student2)

lecturer1 = Lecturer('Ivan', 'Ivanov')
lecturer1.courses_attached += ['Python', 'Git']
lecturer1.grades = {'Python': [9, 8, 10, 9, 10], 'Git': [9, 8, 9]}

lecturer2 = Lecturer('Petr', 'Petrov')
lecturer2.courses_attached += ['Python', 'Java']
lecturer2.grades = {'Python': [7, 6, 8, 7], 'Java': [9, 8, 7, 9]}

print("\nЛектор 1:")
print(lecturer1)
print("\nЛектор 2:")
print(lecturer2)

reviewer1 = Reviewer('Some', 'Buddy')
reviewer1.courses_attached += ['Python', 'Git']

reviewer2 = Reviewer('John', 'Doe')
reviewer2.courses_attached += ['Python', 'Java']

print("\nПроверяющий 1:")
print(reviewer1)
print("\nПроверяющий 2:")
print(reviewer2)

print("\n--- Reviewer.rate_hw() ---")
print(reviewer1.rate_hw(student1, 'Python', 10))
print(reviewer1.rate_hw(student1, 'Python', 9))
print(reviewer1.rate_hw(student2, 'Python', 8))
print(reviewer1.rate_hw(student1, 'Git', 9))

print("\n--- Lecturer.rate_hw() ---")
print(lecturer1.rate_hw(student1, 'Python', 10))

print("\n--- Student.rate_lecturer() ---")
print(student1.rate_lecturer(lecturer1, 'Python', 9))
print(student1.rate_lecturer(lecturer1, 'Git', 10))
print(student2.rate_lecturer(lecturer2, 'Python', 8))
print(student2.rate_lecturer(lecturer2, 'Java', 9))

print("\n--- Student.get_average_grade() ---")
print(f"Средняя оценка {student1.name}: {student1.get_average_grade()}")
print(f"Средняя оценка {student2.name}: {student2.get_average_grade()}")

print("\n--- Lecturer.get_average_grade() ---")
print(f"Средняя оценка {lecturer1.name}: {lecturer1.get_average_grade()}")
print(f"Средняя оценка {lecturer2.name}: {lecturer2.get_average_grade()}")

print("\n--- Сравнение студентов ---")
print(f"{student1.name} > {student2.name}: {student1 > student2}")
print(f"{student1.name} < {student2.name}: {student1 < student2}")

print("\n--- Сравнение лекторов ---")
print(f"{lecturer1.name} > {lecturer2.name}: {lecturer1 > lecturer2}")
print(f"{lecturer1.name} < {lecturer2.name}: {lecturer1 < lecturer2}")

print("\n--- Вывод через __str__ ---")
print(student1)
print(lecturer1)
print(reviewer1)
 
best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']
 
cool_mentor = Mentor('Some', 'Buddy')
cool_mentor.courses_attached += ['Python']
 
cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)

some_student = Student('Ruoy', 'Eman', 'your_gender')
some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses += ['Введение в программирование']
some_student.grades = {'Python': [10, 9, 8, 10], 'Git': [9, 10, 9]}

some_lecturer = Lecturer('Some', 'Buddy')
some_lecturer.courses_attached += ['Python', 'Git']
some_lecturer.grades = {'Python': [9, 8, 10, 9, 10], 'Git': [9, 8]}

some_reviewer = Reviewer('Some', 'Buddy')
some_reviewer.courses_attached += ['Python']
 
print(best_student.grades)

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) 
print(isinstance(reviewer, Mentor)) 
print(lecturer.courses_attached)    
print(reviewer.courses_attached)    

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')
 
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']
 
print(student.rate_lecturer(lecturer, 'Python', 7))   
print(student.rate_lecturer(lecturer, 'Java', 8))     
print(student.rate_lecturer(lecturer, 'С++', 8))      
print(student.rate_lecturer(reviewer, 'Python', 6))  

print(lecturer.grades)  

print(some_lecturer)
print(some_reviewer)
print(some_student)