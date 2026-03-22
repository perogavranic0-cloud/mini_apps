class Student:

    class_year = 2026
    num_students = 0

    def __init__(self, name, age):
        

        self.name = name
        self.year = age
        Student.num_students += 1



student1 = Student("Mark", 25)

student2 = Student("John", 23)

student3 = Student("Ivana", 22)

student4 = Student("Ana", 37)



print(f"Graduating class of {Student.class_year} has {Student.num_students} students.")

print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)