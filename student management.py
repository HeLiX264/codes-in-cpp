import pickle

class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

def add_student():
    roll = int(input("Roll No: "))
    name = input("Name: ")
    marks = float(input("Marks: "))
    s = Student(roll, name, marks)
    with open("students.dat", "ab") as f:
        pickle.dump(s, f)

def display_students():
    try:
        with open("students.dat", "rb") as f:
            while True:
                s = pickle.load(f)
                print(s.roll, s.name, s.marks)
    except EOFError:
        pass

def search_student():
    r = int(input("Enter Roll No to search: "))
    found = False
    with open("students.dat", "rb") as f:
        try:
            while True:
                s = pickle.load(f)
                if s.roll == r:
                    print("Found:", s.roll, s.name, s.marks)
                    found = True
        except EOFError:
            pass
    if not found:
        print("Not found")

while True:
    print("\n1.Add 2.Display 3.Search 4.Exit")
    ch = int(input("Choice: "))
    if ch == 1: add_student()
    elif ch == 2: display_students()
    elif ch == 3: search_student()
    else: break
