from django.shortcuts import render
import pandas as pd
import os
import joblib
from .forms import ImageUploadForm
from django.conf import settings

# Load ML model and CSV dataset once
model_path = os.path.join('D:/face_detection/face_detection/ml_model', 'gender_model.pkl')
model = joblib.load(model_path)

data_path = 'D:/face_detection/face_detection/dataset/student_info.csv'
df = pd.read_csv(data_path)

def home(request):
    form = ImageUploadForm()
    return render(request, 'result_app/home.html', {'form': form})

def predict_result(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.cleaned_data['image']
            image_name = image.name

            # Save uploaded image
            image_path = os.path.join(settings.MEDIA_ROOT, image_name)
            with open(image_path, 'wb+') as destination:
                for chunk in image.chunks():
                    destination.write(chunk)

            # Search for student record
            try:
                student = df[df['Image'] == image_name].iloc[0]

                # Only pass 3 trained features to model
                features = [
                    float(student['Maths']),
                    float(student['Science']),
                    float(student['English']),
                ]

                gender = model.predict([features])[0]
                gender_label = 'Male' if gender == 1 else 'Female'

                context = {
                    'image_url': os.path.join(settings.MEDIA_URL, image_name),
                    'name': student['Name'],
                    'maths': student['Maths'],
                    'science': student['Science'],
                    'english': student['English'],
                    'attendance': student['Attendance'],  # still shown in result
                    'result': student['Result'],
                    'gender': gender_label
                }

            except IndexError:
                context = {
                    'error': 'Student data not found for this image.',
                    'image_url': os.path.join(settings.MEDIA_URL, image_name)
                }

            return render(request, 'result_app/result.html', context)

    return render(request, 'result_app/home.html', {'form': ImageUploadForm()})
