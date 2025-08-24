import os

male_path = r"D:\face_detection\face_detection\dataset\male"
female_path = r"D:\face_detection\face_detection\dataset\female"

print("[INFO] Checking paths...")
print("Male folder exists:", os.path.isdir(male_path))
print("Female folder exists:", os.path.isdir(female_path))
