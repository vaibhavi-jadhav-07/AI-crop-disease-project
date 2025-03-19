import os
import pickle
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

# Load the original data
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
ML_MODELS_DIR = os.path.join(BASE_DIR, 'models', 'ML_models')

# Create models directory if it doesn't exist
os.makedirs(ML_MODELS_DIR, exist_ok=True)

# Load the original data (you'll need to replace this with your actual data)
# For now, let's create some sample data
def create_sample_data():
    # Fertilizer recommendation data
    np.random.seed(42)
    n_samples = 1000
    
    # Generate numeric features (N, P, K, temperature, humidity, moisture, pH)
    num_features = np.random.rand(n_samples, 7)
    
    # Generate categorical features (soil type, crop type)
    soil_types = np.random.randint(0, 5, n_samples)  # 5 soil types
    crop_types = np.random.randint(0, 11, n_samples)  # 11 crop types
    
    # Generate target (fertilizer class)
    y_fertilizer = np.random.randint(0, 7, n_samples)  # 7 fertilizer classes
    
    # Crop recommendation data
    crop_features = np.random.rand(n_samples, 7)  # N, P, K, temperature, humidity, pH, rainfall
    y_crop = np.random.randint(0, 22, n_samples)  # 22 crop types
    
    return {
        'fertilizer': {
            'num_features': num_features,
            'cat_features': np.column_stack([soil_types, crop_types]),
            'target': y_fertilizer
        },
        'crop': {
            'features': crop_features,
            'target': y_crop
        }
    }

# Create and save the models
def create_and_save_models(data):
    # Fertilizer recommendation model
    fertilizer_scaler = StandardScaler()
    scaled_features = fertilizer_scaler.fit_transform(data['fertilizer']['num_features'])
    
    # Combine scaled numeric features with categorical features
    fertilizer_features = np.concatenate([
        scaled_features,
        data['fertilizer']['cat_features']
    ], axis=1)
    
    fertilizer_model = DecisionTreeClassifier(random_state=42)
    fertilizer_model.fit(fertilizer_features, data['fertilizer']['target'])
    
    # Save fertilizer models
    with open(os.path.join(ML_MODELS_DIR, 'fertilizer_scaler.pkl'), 'wb') as f:
        pickle.dump(fertilizer_scaler, f)
    with open(os.path.join(ML_MODELS_DIR, 'fertilizer_model.pkl'), 'wb') as f:
        pickle.dump(fertilizer_model, f)
    
    # Crop recommendation model
    crop_scaler = StandardScaler()
    scaled_features = crop_scaler.fit_transform(data['crop']['features'])
    
    crop_model = DecisionTreeClassifier(random_state=42)
    crop_model.fit(scaled_features, data['crop']['target'])
    
    # Save crop models
    with open(os.path.join(ML_MODELS_DIR, 'crop_scaler.pkl'), 'wb') as f:
        pickle.dump(crop_scaler, f)
    with open(os.path.join(ML_MODELS_DIR, 'crop_model.pkl'), 'wb') as f:
        pickle.dump(crop_model, f)

if __name__ == '__main__':
    print("Creating sample data...")
    data = create_sample_data()
    
    print("Training and saving models...")
    create_and_save_models(data)
    
    print("Models have been retrained and saved successfully!") 