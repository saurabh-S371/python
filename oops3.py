class student:
    def __init__(self, name,age):
        self.name = name
        print("name")
        self.age = age
        print("age")


#creating an object of the class Student
s1 = student("rajeev", 20)
print(s1.age ,s1.age) # rajeev

s2 = student("saurabh" ,30)
print(s2.name , s2.age) # saurabh
s3 = student("saurabh" ,40)
print(s3.name ,s3.age) # saurabh
    