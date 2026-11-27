from student import student_details

def test_student():
    assert student_details("Amruth", "01", "KLE College", "Hubli") == ("Amruth", "01", "KLE College", "Hubli")

def test_student_another():
    assert student_details("Rahul", "02", "BVB", "Dharwad") == ("Rahul", "02", "BVB", "Dharwad")