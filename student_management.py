menu=["1: Add student",
      "2: Show all students",
      "3: Search for students",
      "4: Delete student",
      "5: Show class average",
      "6: Exit"]
def show_menu(menu):
    for option in menu:
        print(option)
show_menu(menu)

choice=input("choose between 1-6? ")
students={}
while choice!="6":
    if choice== "1":
       student=input("Add student name? ")
       grade=(input("insert your grade? "))
       students[student]=float(grade)
       
    elif choice=='2':
        if len(students)==0:
            print("No students yet. Add a student first.")
        for student in students:
            print(f"{student}: {students[student]}")

    elif choice=="3":
        student=input("search for student if exist? ")
        if student in students:
            print(students[student])
        else:
            print("student not found")

    elif choice=="4":
            student=input("search for student if exist delete his name ? ")
            if student in students:
             del students[student]
             print(f"{student} was deleted")
            else:
                 print("Student not found")
    elif choice=="5":
        if len(students)==0:
            print("No students yet. Add a student first.")
        else :  
            total=0
            for student in students:
                total=total+students[student]
        
            average=total/len(students)
            print(f"Average is: {average}")

    else:
            print("Invalid choice")
    show_menu(menu)         
    choice=input("choose from 1-6 ")
print("Exit")
