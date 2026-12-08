# Inheritance is a fundamental concept in object-oriented programming (OOP) that allows a class (called a child or derived class) to inherit attributes and methods from another class (called a parent or base class).

class User():
    def login(self):
        print("login ")

    def register(self):
            print("register ")

class Student(User):
     def watch_course(self):
          print("watch classs")


st=Student()
st.register() 
st.login()
st.watch_course()

# Types 

# 1 single level 
# A() 
# B(A)

# 2 MultiLevel Inheritance
# A() 
# B(A)
# C(B)
# D(C)

# 3 Hierarchical
# A() 
# B(A) 
# C(A)
# D(A)

#4 Multiple 
# A() 
# B() 
# C(A,B)
