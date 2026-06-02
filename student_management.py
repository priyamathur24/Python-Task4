
class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "D"

    def display_details(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())

# Creating object
student1 = Student("Priya", 121, 91)
student2 = Student("Riya",122,85)

# Display details
student1.display_details()
student2.display_details()