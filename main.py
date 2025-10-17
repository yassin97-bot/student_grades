
def student_status(grades):
    aver = sum(grades) / len(grades)  
    print("Average:", aver)
    if aver >= 50:
        print("Status: Pass")
    else:
        print("Status: Fail")

student1 = [33, 50, 73]
student2 = [37, 47, 55]

student_status(student1)
student_status(student2)

