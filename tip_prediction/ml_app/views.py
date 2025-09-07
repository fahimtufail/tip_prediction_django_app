from django.shortcuts import render
import joblib
import os
import numpy as np
from sklearn.preprocessing import LabelEncoder
from .forms import TipPredictionForm

# Load the model
model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                         'ml_project', 'models', 'xgb_model.pkl')
model = joblib.load(model_path)

# Initialize label encoders
sex_encoder = LabelEncoder()
sex_encoder.fit(['Female', 'Male'])

smoker_encoder = LabelEncoder()
smoker_encoder.fit(['No', 'Yes'])

day_encoder = LabelEncoder()
day_encoder.fit(['Thur', 'Fri', 'Sat', 'Sun'])

time_encoder = LabelEncoder()
time_encoder.fit(['Lunch', 'Dinner'])

def home(request):
    return render(request, 'ml_app/home.html')

def predict(request):
    prediction = None
    if request.method == 'POST':
        form = TipPredictionForm(request.POST)
        if form.is_valid():
            # Get form data
            total_bill = form.cleaned_data['total_bill']
            sex = sex_encoder.transform([form.cleaned_data['sex']])[0]
            smoker = smoker_encoder.transform([form.cleaned_data['smoker']])[0]
            day = day_encoder.transform([form.cleaned_data['day']])[0]
            time = time_encoder.transform([form.cleaned_data['time']])[0]
            size = form.cleaned_data['size']

            # Make prediction
            features = np.array([[total_bill, sex, smoker, day, time, size]])
            prediction = round(float(model.predict(features)[0]), 2)
    else:
        form = TipPredictionForm()

    return render(request, 'ml_app/predict.html', {
        'form': form,
        'prediction': prediction
    })
