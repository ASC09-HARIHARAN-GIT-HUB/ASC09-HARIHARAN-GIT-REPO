class Student:
    def __init__(self):
        self.student_id = 0
        self.student_name = ""
        self.city = ""
        self.marks1 = 0
        self.marks2 = 0
        self.marks3 = 0
        self.fee_per_month = 0.0
        self.is_eligible_for_scholarship = False

    def set_student_id(self, sid): self.student_id = sid
    def set_student_name(self, name): self.student_name = name
    def set_city(self, city): self.city = city
    def set_marks1(self, m): self.marks1 = m
    def set_marks2(self, m): self.marks2 = m
    def set_marks3(self, m): self.marks3 = m
    def set_fee_per_month(self, fee): self.fee_per_month = fee
    def set_eligibility(self, status): self.is_eligible_for_scholarship = status

    def get_student_name(self): return self.student_name
    def get_fee_per_month(self): return self.fee_per_month
    def get_annual_fee(self): return self.fee_per_month * 12
    def get_total_marks(self): return self.marks1 + self.marks2 + self.marks3
    def get_average(self): return self.get_total_marks() / 3
    def get_result(self):
        return "pass" if self.marks1 > 60 and self.marks2 > 60 and self.marks3 > 60 else "fail"

s1 = Student()
s1.set_student_name("Arivu")
s1.set_marks1(85)
s1.set_marks2(92)
s1.set_marks3(78)
s1.set_fee_per_month(1000)
s1.set_eligibility(True)

s2 = Student()
s2.set_student_name("Aatral")
s2.set_marks1(60)
s2.set_marks2(62)
s2.set_marks3(58)
s2.set_fee_per_month(800)
s2.set_eligibility(False)

s3 = Student()
s3.set_student_name("Chandra")
s3.set_marks1(75)
s3.set_marks2(68)
s3.set_marks3(90)
s3.set_fee_per_month(950)
s3.set_eligibility(True)

students = [s1, s2, s3]

highest = max(students, key=lambda s: s.get_total_marks())
print("Topper:", highest.get_student_name())

lowest_fee = min(students, key=lambda s: s.get_fee_per_month())
print("Lowest Fee:", lowest_fee.get_student_name(), "-", lowest_fee.get_fee_per_month())

for s in students:
    print("Name:", s.get_student_name())
    print("Total Marks:", s.get_total_marks())
    print("Average:", s.get_average())
    print("Result:", s.get_result())
    print("Scholarship:", s.is_eligible_for_scholarship)
    print()
