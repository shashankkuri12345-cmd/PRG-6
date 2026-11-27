from student import student_details

def test_student():
    assert student_details("Amruth", "01", "KLE College", "Hubli", "amruth@gmail.com") == ("Amruth", "01", "KLE College", "Hubli", "amruth@gmail.com")

def test_student_another():
    assert student_details("Rahul", "02", "BVB", "Dharwad", "rahul@gmail.com") == ("Rahul", "02", "BVB", "Dharwad", "rahul@gmail.com")