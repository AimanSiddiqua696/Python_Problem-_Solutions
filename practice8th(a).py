# CREATE A STUDENT CLASS THAT TAKES NAME AND MARKS OF 3 SUBJECTS AS ARGUMENT
# IN CONSTRUCTOR.THEN CREATE A METHOD TO PRINNT THE AVERAGE.
# program written by my thinking
class Student:
    def __init__(self,name,marks1,marks2,marks3):
        self.name=name
        self.marks1=marks1
        self.marks2=marks2
        self.marks3=marks3

    # average=("marks1"+"marks2"+"marks3")/3
    # print(average)
    def average(self):
     print(self.name,self.marks1,self.marks2,self.marks3)
     average=(self.marks1+self.marks2+self.marks3)/3
     print("average:",average)

s1=Student("Aiman",98,97,96)
s1.average()
# NOW THIS PROGRAM IS DONE BY FOR LOOP AND  LIST
class Student:
   def __init__(self,name,marks):
    self.name=name
    self.marks=marks
   def get_avg(self):
    sum=0
    for val in self.marks:
          sum +=val
    print("AoA",self.name,"your marks are",sum/3)
s1=Student("aiman",[98,99,97])
s1.get_avg()
# way of directly change attribute's value in class and objects
s1.name="ironman"
s1.get_avg()

      