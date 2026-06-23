class Student:
    def __init__(self, name, age, skill, phone_number):
        self.name = name
        self.age = age
        self.skill = skill
        self.level = 1          
        self.attendance = 0      
        self.remark = "Good"    

        self.__phone_number = phone_number

        
    
    def display_info(self):
        print("------ Student Information ------")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Skill:", self.skill)
        print("Level:", self.level)
        print("Attendance:", self.attendance)
        print("Remark:", self.remark)
        print("---------------------------------\n")

  
    def update_skill(self, new_skill):
        self.skill = new_skill
        print(self.name, "is now learning", self.skill)

  
    def progress_level(self):
        self.level += 1
        print(self.name, "has moved to Level", self.level)


    def mark_attendance(self):
        self.attendance += 1
        print(self.name, "attended class.")
        print("Total Attendance:", self.attendance)


    def update_remark(self, new_remark):
        self.remark = new_remark
        print(self.name + "'s remark has been updated to:", self.remark)


    def show_phone_number(self):
        print("Phone Number:", self.__phone_number)




student1 = Student("Joel", 20, "Python", "08012345678")
student2 = Student("Mary", 22, "Web Development", "08198765432")


student1.display_info()

student1.mark_attendance()
student1.mark_attendance()

student1.progress_level()

student1.update_skill("Computer Science")

student1.update_remark("Excellent")

student1.display_info()


student1.show_phone_number()


print("\n")

student2.display_info()

student2.mark_attendance()
student2.progress_level()
student2.progress_level()

student2.update_remark("Very Good")

student2.display_info()

student2.show_phone_number()