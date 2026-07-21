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
    
class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        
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
 
best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']
 
cool_mentor = Mentor('Some', 'Buddy')
cool_mentor.courses_attached += ['Python']
 
cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)
 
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