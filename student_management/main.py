from student import Student


def main():
    students = [
            Student("Kim", 20, 90), 
            Student("Lee", 22, 75),
            Student("Park", 21, 60)
                ]
    for s in students:
        Student.show_info(s)


if __name__ == "__main__":
    main()
