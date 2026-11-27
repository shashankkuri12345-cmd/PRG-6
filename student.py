import sys

def student_details(name, usn, college, city, email):
    return name, usn, college, city, email

if __name__ == "__main__":
    name = sys.argv[1]
    usn = sys.argv[2]
    college = sys.argv[3]
    city = sys.argv[4]
    email = sys.argv[5]

    print("Student Name:", name)
    print("USN:", usn)
    print("College:", college)
    print("City:", city)
    print("Email:", email)