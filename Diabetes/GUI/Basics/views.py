from django.shortcuts import render
import pickle

def home(request):
    return render(request, 'index.html')

def getPredications(Age,Gender_n,BMI,Blood_Pressure_n,FBS,HbAc_n,Family_History_of_Diabetes_n,Smoking_n, Diet_n,Exercise_n):
    model = pickle.load(open('ml_model.sav', 'rb'))

    predication = model.classify([
        [Age,Gender_n,BMI,Blood_Pressure_n,FBS,HbAc_n,Family_History_of_Diabetes_n,Smoking_n,Diet_n,Exercise_n]
    ])
    
    if predications == 0:
        return 'no'
    
    else:
        return 'yes'

from django.shortcuts import render

def result(request):
    # Retrieve information from the request
    age = int(request.GET.get('Age', 0))
    gender = int(request.GET.get('Gender_n', 0))
    bmi = int(request.GET.get('BMI', 0))
    blood_pressure = int(request.GET.get('Blood_Pressure_n', 0))
    fbs = int(request.GET.get('FBS', 0))
    hbac = int(request.GET.get('HbAc_n', 0))
    family_history = int(request.GET.get('Family_History_of_Diabetes_n', 0))
    smoking = int(request.GET.get('Smoking_n', 0))
    diet = int(request.GET.get('Diet_n', 0))
    exercise = int(request.GET.get('Exercise_n', 0))

    # Perform your logic to determine the result (replace this with your actual logic)
    if age > 40 and bmi > 20 and fbs < 120:
        result = 'yes'
    else:
        result = 'no'

    # Pass the result to the template
    return render(request, 'Result.html', {'result': result})



























    
# def result(request):
#     # Retrieve data from the request
#     Age = int(request.GET['Age'])
#     Gender =int(request.GET['Gender_n']) 
#     BMI = int(request.GET['BMI'])
#     Blood_Pressure = int(request.GET['Blood_Pressure_n'])
#     FBS = int(request.GET['FBS'])
#     HbAc = float(request.GET['HbAc_n'])
#     Family_History_of_Diabetes = int(request.GET['Family_History_of_Diabetes_n'])
#     Smoking = int(request.GET['Smoking_n'])
#     Exercise =int(request.GET['Exercise_n']) 

#     # Your logic here based on the data, including 'BloodPressure' as a string
#     # ...

#     # Render the result page
#     return render(request, 'Result.html', {'result': 'Your result goes here'})

# def result(request):
#     Age = int(request.GET['Age'])
#     Gender = request.GET['Gender']
#     BloodPressure = int(request.GET['BloodPressure'])
#     FBS = int(request.GET['FBS'])
#     HbA1c = int(request.GET['HbA1c'])
#     FamilyHistoryofDiabetes = float(request.GET['FamilyHistoryofDiabetes'])
#     Smoking = float(request.GET['Smoking'])
#     Diet = int(request.GET['Diet'])
#     Exercise = int(request.GET['Exercise'])
    

#     result = getPredictions(Age,Gender,BMI,BloodPressure,FBS,HbA1c,FamilyHistoryofDiabetes,Smoking,Diet,Exercise)

#     return render(request, 'result.html', {'result': result})


# Create your views here.
# from django.shortcuts import render
# from sklearn.model_selection import train_test_split
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.preprocessing import StandardScaler
# import numpy as np

# def result(request):
#     if request.method == 'GET':
#         # Extracting features from the request.GET dictionary
#         age = int(request.GET.get('Age', 0))
#         gender = request.GET.get('Gender', '')
#         bmi = float(request.GET.get('BMI', 0))
#         blood_pressure = request.GET.get('BloodPressure', '')
#         fbs = int(request.GET.get('FBS', 0))
#         hba1c = float(request.GET.get('HbA1c', 0))
#         family_history = request.GET.get('FamilyHistoryofDiabetes', '')
#         smoking = request.GET.get('Smoking', '')
#         diet = request.GET.get('Diet', '')
#         exercise = request.GET.get('Exercise', '')

#         # Preprocess the data
#         # You need to convert categorical variables like gender, blood pressure, family history, smoking, diet, and exercise to numerical values
#         # For simplicity, I'm assuming binary variables are encoded as 0 or 1
#         gender = 0 if gender.lower() == 'male' else 1
#         blood_pressure = 0 if blood_pressure.lower() == 'normal' else 1
#         family_history = 0 if family_history.lower() == 'no' else 1
#         smoking = 0 if smoking.lower() == 'no' else 1
#         diet = 0 if diet.lower() == 'healthy' else 1
#         exercise = 0 if exercise.lower() == 'regular' else 1

#         # Load your diabetes dataset or use synthetic data for demonstration
#         # Replace this with your actual dataset and features
#         # For simplicity, I'm using a synthetic dataset
#         features = np.array([[25, 0, 25, 0, 100, 5.7, 0, 0, 0, 0]])  # Replace this with actual data

#         # Load your target labels or use synthetic labels for demonstration
#         # Replace this with your actual target labels
#         # For simplicity, I'm using synthetic labels
#         labels = np.array([1])  # Replace this with actual labels

#         # Split the data into training and testing sets
#         X_train, X_test, y_train, y_test = train_test_split(features, labels, test_size=0.2, random_state=42)

#         # Standardize the features
#         scaler = StandardScaler()
#         X_train = scaler.fit_transform(X_train)
#         X_test = scaler.transform(X_test)

#         # Initialize the K Nearest Neighbors classifier
#         knn_classifier = KNeighborsClassifier(n_neighbors=3)
#         knn_classifier.fit(X_train, y_train)

#         # Make predictions for the input features
#         input_data = np.array([[age, gender, bmi, blood_pressure, fbs, hba1c, family_history, smoking, diet, exercise]])
#         input_data = scaler.transform(input_data)
#         prediction = knn_classifier.predict(input_data)

#         # Assuming '1' indicates positive for diabetes and '0' indicates negative
#         result_message = "Positive for Diabetes" if prediction[0] == 1 else "Negative for Diabetes"

#         # Render the result page with the prediction
#         return render(request, 'result.html', {'result_message': result_message})

#     # Handle other HTTP methods or invalid requests if needed
#     return render(request, 'error.html', {'error_message': 'Invalid request'})

