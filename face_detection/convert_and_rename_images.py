import os
from PIL import Image

# Correct full paths
male_folder = r"D:\face_detection\face_detection\dataset\male"
female_folder = r"D:\face_detection\face_detection\dataset\female"
output_folder = r"D:\face_detection\face_detection\dataset\processed"

# Create output directory if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

def process_images(folder_path, prefix, start_index):
    if not os.path.isdir(folder_path):
        print(f"[ERROR] Folder not found: {folder_path}")
        return start_index

    count = start_index
    for filename in sorted(os.listdir(folder_path)):
        file_path = os.path.join(folder_path, filename)
        try:
            img = Image.open(file_path).convert("RGB")
            new_filename = f"{prefix}{count}.jpg"
            output_path = os.path.join(output_folder, new_filename)
            img.save(output_path, "JPEG")
            print(f"[SAVED] {output_path}")
            count += 1
        except Exception as e:
            print(f"[SKIPPED] {file_path} | Reason: {e}")
    return count

print("[INFO] Processing male images...")
next_index = process_images(male_folder, "s", 1)

print("[INFO] Processing female images...")
process_images(female_folder, "f", 1)

print("\nAll images processed and saved in:", output_folder)
