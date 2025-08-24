import csv

# Sample student data
students = [
    ("s1.jpg", "Rohan Verma", 78, 88, 92, "Pass", "Male"),
    ("s2.jpg", "Aryan Singh", 66, 74, 81, "Pass", "Male"),
    ("s3.jpg", "Kunal Shah", 60, 55, 64, "Fail", "Male"),
    ("s4.jpg", "Vikram Rao", 83, 77, 89, "Pass", "Male"),
    ("s5.jpg", "Neel Patel", 69, 75, 72, "Pass", "Male"),
    ("s6.jpg", "Ankit Jain", 49, 63, 58, "Fail", "Male"),
    ("s7.jpg", "Ritik Kapoor", 85, 88, 94, "Pass", "Male"),
    ("s8.jpg", "Yash Thakur", 70, 73, 84, "Pass", "Male"),
    ("s9.jpg", "Aditya Das", 45, 61, 66, "Fail", "Male"),
    ("s10.jpg", "Neeraj Mehta", 67, 69, 76, "Pass", "Male"),
    ("f1.jpg", "Priya Mehta", 82, 91, 95, "Pass", "Female"),
    ("f2.jpg", "Sneha Roy", 54, 63, 71, "Pass", "Female"),
    ("f3.jpg", "Anjali Sharma", 75, 86, 88, "Pass", "Female"),
    ("f4.jpg", "Meera Nair", 62, 60, 74, "Pass", "Female"),
    ("f5.jpg", "Ritika Gupta", 48, 51, 65, "Fail", "Female"),
    ("f6.jpg", "Neha Sinha", 90, 85, 93, "Pass", "Female"),
    ("f7.jpg", "Swati Agarwal", 72, 78, 95, "Pass", "Female"),
    ("f8.jpg", "Kavya Iyer", 64, 69, 71, "Pass", "Female"),
    ("f9.jpg", "Divya Negi", 89, 57, 71, "Fail", "Female"),
    ("f10.jpg", "Tanya Jain", 88, 82, 97, "Pass", "Female"),
]

# Output path
csv_path = "D:/face_detection/face_detection/dataset/student_info.csv"

# Write CSV
with open(csv_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Image", "Name", "Maths", "Science", "English", "Result", "Gender"])
    writer.writerows(students)

print(f"[INFO] CSV created at: {csv_path}")
