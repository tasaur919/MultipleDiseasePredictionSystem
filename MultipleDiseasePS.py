import os
import pickle
import streamlit as st
from streamlit_option_menu import option_menu
import google.generativeai as genai

# Set page configuration
st.set_page_config(page_title="Health Assistant",
                   layout="wide",
                   page_icon="🆘")

# Set Gemini API key (for development only; use environment variable in production)
API_KEY = "AIzaSyD3oRUhrfx3Nu0dT5Rmkqyy8-z2ZolPKCA"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(model_name="gemini-2.0-flash")

# Get the working directory
working_dir = os.path.dirname(os.path.abspath(__file__))

# Load saved models
diabetes_model = pickle.load(open(r'C:\Users\HP\OneDrive\Desktop\MDPS\save model/diabetes_model.sav', 'rb'))
heart_disease_model = pickle.load(open(r'C:\Users\HP\OneDrive\Desktop\MDPS\save model/heart_disease_model.sav', 'rb'))
parkinsons_model = pickle.load(open(r'C:\Users\HP\OneDrive\Desktop\MDPS\save model/parkinsons_model.sav', 'rb'))

# Sidebar navigation
with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           ['Diabetes Prediction',
                            'Heart Disease Prediction',
                            'Parkinsons Prediction',
                            'Chat with me'],
                           menu_icon='hospital-fill',
                           icons=['activity', 'heart', 'person', 'chat'],
                           default_index=0)

# Diabetes Prediction
if selected == 'Diabetes Prediction':
    st.title('Diabetes Prediction using ML')
    col1, col2, col3 = st.columns(3)

    with col1:
        Pregnancies = st.number_input('Number of Pregnancies', value=None , placeholder="e.g. 0-17" ,min_value=0,max_value=17)
    with col2:
        Glucose = st.number_input('Glucose Level',value=None , placeholder="e.g. 0-199")
    with col3:
        BloodPressure = st.number_input('Blood Pressure value',value=None ,min_value=0, max_value=122, placeholder="e.g. 0-122")
    with col1:
        SkinThickness = st.number_input('Skin Thickness value',value=None ,min_value=0, max_value=99, placeholder="e.g. 0-99")
    with col2:
        Insulin = st.number_input('Insulin Level',value=None ,min_value=0, max_value=846, placeholder="e.g. 0-846")
    with col3:
        BMI = st.number_input('BMI value',value=None , placeholder="e.g. 0-67.1")
    with col1:
        DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function value',value=None ,min_value=0.078, max_value=2.42, placeholder="e.g. 0.078-2.42")
    with col2:
        Age = st.number_input('Age of the Person',value=None ,min_value=0, max_value=100, placeholder="e.g. 1-100")

    diab_diagnosis = ''
    if st.button('Diabetes Test Result'):
        try:
            user_input = [float(x) for x in [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]]
            diab_prediction = diabetes_model.predict([user_input])
            diab_diagnosis = 'The person is diabetic' if diab_prediction[0] == 1 else 'The person is not diabetic'
        except:
            diab_diagnosis = 'Please enter valid inputs.'

    st.success(diab_diagnosis)

# Heart Disease Prediction
if selected == 'Heart Disease Prediction':
    st.title('Heart Disease Prediction using ML')
    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input('Age',value=None,min_value=0,max_value=120, placeholder="e.g. 1-120")
    with col2:
        sex = st.number_input('Sex (M=1, F=0)',value=None,min_value=0,max_value=1, placeholder="e.g. 0 or 1")
    with col3:
        cp = st.number_input('Chest Pain types (0-3)',value=None,min_value=0,max_value=3, placeholder="e.g. 0-3")
    with col1:
        trestbps = st.number_input('Resting Blood Pressure',value=None,min_value=60,max_value=200, placeholder="e.g. 60-200")
    with col2:
        chol = st.number_input('Serum Cholesterol (mg/dl)',value=None,min_value=0,max_value=500, placeholder="e.g. 0-500 mg/dl")
    with col3:
        fbs = st.number_input('Fasting Blood Sugar > 120 mg/dl (0 or 1)',value=None,min_value=0,max_value=1, placeholder="e.g. 0 or 1")
    with col1:
        restecg = st.number_input('Resting ECG results 0-2',value=None,min_value=0,max_value=2, placeholder="e.g. 0-2 ,(0=normal,2=have problems)")
    with col2:
        thalach = st.number_input('Max Heart Rate achieved',value=None,min_value=0,max_value=500, placeholder="e.g. 0-300")
    with col3:
        exang = st.number_input('Exercise Induced Angina (0 or 1)',value=None,min_value=0,max_value=1, placeholder="e.g. 0 or 1")
    with col1:
        oldpeak = st.number_input('ST depression induced',value=None,min_value=0,max_value=10, placeholder="e.g. 0-10")
    with col2:
        slope = st.number_input('Slope of peak exercise ST segment',value=None,min_value=0,max_value=2, placeholder="e.g. 0-2")
    with col3:
        ca = st.number_input('Major vessels colored (0–4)',value=None,min_value=0,max_value=4, placeholder="e.g. 0-4")
    with col1:
        thal = st.number_input('Thalassemia (0–3)',value=None,min_value=0,max_value=3, placeholder="e.g. 0-3")

    heart_diagnosis = ''
    if st.button('Heart Disease Test Result'):
        try:
            user_input = [float(x) for x in [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang,
                                             oldpeak, slope, ca, thal]]
            heart_prediction = heart_disease_model.predict([user_input])
            heart_diagnosis = 'The person is having heart disease' if heart_prediction[0] == 1 else 'The person does not have any heart disease'
        except:
            heart_diagnosis = 'Please enter valid inputs.'

    st.success(heart_diagnosis)

# Parkinson’s Prediction
if selected == "Parkinsons Prediction":
    st.title("Parkinson's Disease Prediction using ML")
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        MDVPFo=st.number_input('MDVP:Fo(Hz)',value=None)
    with col2:
        MDVPFhi=st.number_input('MDVP:Fhi(Hz)',value=None)
    with col3:
        MDVPFlo=st.number_input('MDVP:Flo(Hz)',value=None)
    with col4:
        MDVPJitter=st.number_input('MDVP:Jitter(%)',value=None)
    with col5:
        MDVPJitter=st.number_input('MDVP:Jitter(Abs)',value=None)
        
        
    with col1:
        MDVPRAP=st.number_input('MDVP:RAP',value=None)
    with col2:
        MDVPPPQ=st.number_input('MDVP:PPQ',value=None)
    with col3:
        JitterDDP=st.number_input('Jitter:DDP',value=None)
    with col4:
        MDVPShimmer=st.number_input('MDVP:Shimmer',value=None)
    with col5:
        MDVPShimmer=st.number_input('MDVP:Shimmer(dB)',value=None)
    
    
    with col1:
        ShimmerAPQ3=st.number_input('Shimmer:APQ3',value=None)
    with col2:
        ShimmerAPQ5=st.number_input('Shimmer:APQ5',value=None)
    with col3:
        MDVPAPQ=st.number_input('MDVP:APQ',value=None)
    with col4:
        ShimmerDDA=st.number_input('Shimmer:DDA',value=None)
    with col5:
        NHR=st.number_input('NHR',value=None)
    
    
    with col1:
        HNR=st.number_input('HNR',value=None)
    with col2:
        RPDE=st.number_input('RPDE',value=None)
    with col3:
        DFA=st.number_input('DFA',value=None)
    with col4:
        spread1=st.number_input('spread1',value=None)
    with col5:
        spread2=st.number_input('spread2',value=None)
    
    with col1:
        D2=st.number_input('D2',value=None)
    with col2:
        PPE=st.number_input('PPE',value=None)
        
        
        

    parkinsons_diagnosis = ''
    if st.button("Parkinson's Test Result"):
        try:
            user_input = [float(x) for x in [MDVPFo,MDVPFhi,MDVPFlo,MDVPJitter,MDVPJitter, MDVPRAP,MDVPPPQ,JitterDDP,MDVPShimmer,MDVPShimmer,
                                             ShimmerAPQ3,ShimmerAPQ5,MDVPAPQ,ShimmerDDA,NHR,HNR,RPDE,DFA,spread1,spread2,D2,PPE]]
            parkinsons_prediction = parkinsons_model.predict([user_input])
            parkinsons_diagnosis = "The person has Parkinson's disease" if parkinsons_prediction[0] == 1 else "The person does not have Parkinson's disease"
        except:
            parkinsons_diagnosis = 'Please enter valid inputs.'

    st.success(parkinsons_diagnosis)

# Chatbot Page
if selected == 'Chat with me':
    st.title("Gemini 2.0 Flash Chatbot")
    user_input = st.text_input("Ask a question:", key="chat_input")
    
    if st.button("Ask"):
        if user_input:
            try:
                response = model.generate_content({user_input})
                st.subheader("The Response is:")
                st.write(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Please enter a question.") 
