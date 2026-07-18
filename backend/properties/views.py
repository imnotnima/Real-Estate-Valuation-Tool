import os
import joblib
import pandas as pd
from django.conf import settings
from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Property 
from .serializers import PropertySerializer

# Path to your model
MODEL_PATH = os.path.abspath(os.path.join(settings.BASE_DIR, '..', 'models', 'house_model.pkl'))

# Feature list used during training
FEATURE_NAMES = [
    'Area', 'Room', 'Parking', 'Warehouse', 'Elevator', 'Address_Abbasabad', 
    'Address_Absard', 'Address_Abuzar', 'Address_Afsarieh', 'Address_Ahang', 
    'Address_Air Force', 'Address_Ajudaniye', 'Address_Alborz Complex', 
    'Address_Aliabad South', 'Address_Amir Bahador', 'Address_Amirabad', 
    'Address_Amirieh', 'Address_Andisheh', 'Address_Aqdasieh', 'Address_Araj', 
    'Address_Argentina', 'Address_Atabak', 'Address_Azadshahr', 'Address_Azarbaijan', 
    'Address_Azari', 'Address_Baghestan', 'Address_Bahar', 'Address_Baqershahr', 
    'Address_Beryanak', 'Address_Boloorsazi', 'Address_Central Janatabad', 
    'Address_Chahardangeh', 'Address_Chardangeh', 'Address_Chardivari', 
    'Address_Chidz', 'Address_Damavand', 'Address_Darabad', 'Address_Darakeh', 
    'Address_Darband', 'Address_Daryan No', 'Address_Dehkade Olampic', 
    'Address_Dezashib', 'Address_Dolatabad', 'Address_Dorous', 
    'Address_East Ferdows Boulevard', 'Address_East Pars', 'Address_Ekbatan', 
    'Address_Ekhtiarieh', 'Address_Elahieh', 'Address_Elm-O-Sanat', 
    'Address_Enghelab', 'Address_Eram', 'Address_Eskandari', 'Address_Fallah', 
    'Address_Farmanieh', 'Address_Fatemi', 'Address_Feiz Garden', 
    'Address_Firoozkooh', 'Address_Firoozkooh Kuhsar', 'Address_Gandhi', 
    'Address_Garden Of Saba', 'Address_Gheitarieh', 'Address_Ghiyamdasht', 
    'Address_Ghoba', 'Address_Gholhak', 'Address_Gisha', 'Address_Golestan', 
    'Address_Haft Tir', 'Address_Hakimiyeh', 'Address_Hashemi', 
    'Address_Hassan Abad', 'Address_Hekmat', 'Address_Heravi', 
    'Address_Heshmatieh', 'Address_Hor Square', 'Address_Islamshahr', 
    'Address_Islamshahr Elahieh', 'Address_Javadiyeh', 'Address_Jeyhoon', 
    'Address_Jordan', 'Address_Kahrizak', 'Address_Kamranieh', 
    'Address_Karimkhan', 'Address_Karoon', 'Address_Kazemabad', 
    'Address_Keshavarz Boulevard', 'Address_Khademabad Garden', 
    'Address_Khavaran', 'Address_Komeil', 'Address_Koohsar', 'Address_Kook', 
    'Address_Lavasan', 'Address_Lavizan', 'Address_Mahallati', 
    'Address_Mahmoudieh', 'Address_Majidieh', 'Address_Malard', 
    'Address_Marzdaran', 'Address_Mehrabad', 'Address_Mehrabad River River', 
    'Address_Mehran', 'Address_Mirdamad', 'Address_Mirza Shirazi', 
    'Address_Moniriyeh', 'Address_Narmak', 'Address_Nasim Shahr', 
    'Address_Nawab', 'Address_Naziabad', 'Address_Nezamabad', 'Address_Niavaran', 
    'Address_North Program Organization', 'Address_Northern Chitgar', 
    'Address_Northern Janatabad', 'Address_Northern Suhrawardi', 
    'Address_Northren Jamalzadeh', 'Address_Ostad Moein', 'Address_Ozgol', 
    'Address_Pakdasht', 'Address_Pakdasht Khatunabad', 'Address_Parand', 
    'Address_Parastar', 'Address_Pardis', 'Address_Pasdaran', 
    'Address_Persian Gulf Martyrs Lake', 'Address_Pirouzi', 'Address_Pishva', 
    'Address_Punak', 'Address_Qalandari', 'Address_Qarchak', 
    'Address_Qasr-Od-Dasht', 'Address_Qazvin Imamzadeh Hassan', 'Address_Railway', 
    'Address_Ray', 'Address_Ray - Montazeri', 'Address_Ray - Pilgosh', 
    'Address_Razi', 'Address_Republic', 'Address_Robat Karim', 'Address_Rudhen', 
    'Address_Saadat Abad', 'Address_Sabalan', 'Address_Sabashahr', 
    'Address_Sadeghieh', 'Address_Safadasht', 'Address_Salehabad', 
    'Address_Salsabil', 'Address_Sattarkhan', 'Address_Seyed Khandan', 
    'Address_Shadabad', 'Address_Shahedshahr', 'Address_Shahr-E-Ziba', 
    'Address_Shahrake Apadana', 'Address_Shahrake Azadi', 'Address_Shahrake Gharb', 
    'Address_Shahrake Madaen', 'Address_Shahrake Qods', 'Address_Shahrake Quds', 
    'Address_Shahrake Shahid Bagheri', 'Address_Shahrakeh Naft', 'Address_Shahran', 
    'Address_Shahrara', 'Address_Shahryar', 'Address_Shams Abad', 
    'Address_Shoosh', 'Address_Si Metri Ji', 'Address_Sohanak', 
    'Address_Southern Chitgar', 'Address_Southern Janatabad', 
    'Address_Southern Program Organization', 'Address_Southern Suhrawardi', 
    'Address_Tajrish', 'Address_Tarasht', 'Address_Taslihat', 'Address_Tehran Now', 
    'Address_Tehransar', 'Address_Telecommunication', 'Address_Tenant', 
    'Address_Thirteen November', 'Address_Vahidieh', 'Address_Vahidiyeh', 
    'Address_Valiasr', 'Address_Vanak', 'Address_Varamin - Beheshti', 
    'Address_Velenjak', 'Address_Villa', 'Address_Water Organization', 
    'Address_Waterfall', 'Address_West Ferdows Boulevard', 'Address_West Pars', 
    'Address_Yaftabad', 'Address_Yakhchiabad', 'Address_Yousef Abad', 
    'Address_Zafar', 'Address_Zaferanieh', 'Address_Zargandeh', 'Address_Zibadasht'
]

# ---------------------------------------------------------
# ViewSets
# ---------------------------------------------------------

class NeighborhoodViewSet(viewsets.ViewSet):
    """
    Returns a static list of neighborhoods based on the ML model's features.
    No database table needed!
    """
    def list(self, request):
        # Extract everything after "Address_" to get a clean list of neighborhood names
        neighborhoods = [
            f.replace('Address_', '') for f in FEATURE_NAMES if f.startswith('Address_')
        ]
        return Response(neighborhoods)

class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer

    def get_model(self):
        if not hasattr(self, '_model'):
            self._model = joblib.load(MODEL_PATH)
        return self._model

    def perform_create(self, serializer):
        model = self.get_model()
        data = serializer.validated_data
        
        # Initialize all features to 0
        input_dict = {feature: 0 for feature in FEATURE_NAMES}
        
        # Assign values from request
        input_dict['Area'] = data.get('area', 0)
        input_dict['Room'] = data.get('room', 0)
        input_dict['Parking'] = 1 if data.get('parking') else 0
        input_dict['Warehouse'] = 1 if data.get('warehouse') else 0
        input_dict['Elevator'] = 1 if data.get('elevator') else 0
        
        # Neighborhood mapping
        neighborhood_key = f"Address_{data.get('neighborhood')}"
        if neighborhood_key in input_dict:
            input_dict[neighborhood_key] = 1
            
        # Create DataFrame and predict
        input_df = pd.DataFrame([input_dict])
        prediction = model.predict(input_df)
        
        serializer.save(price=prediction[0])

# ---------------------------------------------------------
# UI Views
# ---------------------------------------------------------

def index(request):
    return render(request, 'index.html')