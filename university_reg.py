class CourseRegistrationSystem:

    def __init__(self):
        self.students = {}
        self.course_slots = {
            "Math": 4,
            "Physics": 5,
            "Biology": 3,
            "English": 2,
            "Chemistry": 3
        }

    
    def register_course(self, student_id, course):

        if course not in self.course_slots:
            print("Course does not exist")
            return
        
        if self.course_slots[course] <= 0:
            print("No available slots")
            return
        
        if student_id not in self.students:
            self.students[student_id] = []

        if course in self.students[student_id]:
            print("Student already registered")
            return
        

        self.students[student_id].append(course)
        self.course_slots[course] -= 1

        print(student_id, "registered for ", course)


    def withdraw_course(self, student_id, course):

        if student_id in self.students and course in self.students[student_id]:
            self.students[student_id].remove(course)
            self.course_slots[course] += 1

            print (student_id, "withdrawn from ", course)

        else:
            print("Registration not found")

    
    def check_slots(self):
        print("Available course slots: ")
        for course, slots in self.course_slots.items():
            print(course, ", ", slots)

    
    def display_students(self):
        print("Student enrollment: ")
        for student, courses in self.students.items():
            print(student, ": ", courses)


system = CourseRegistrationSystem()


system.register_course("S001", "Math")
system.register_course("S001", "Physics")
system.register_course("S002", "Biology")

system.withdraw_course("S001", "Math")

system.check_slots()
system.display_students()