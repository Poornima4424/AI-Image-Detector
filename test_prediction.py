import tensorflow as tf
import numpy as np

# Model load karein
model = tf.keras.models.load_model('ai_image_detector_model.h5')

# Ek dummy image banayein (224x224x3) 
# Asli test ke liye yahan kisi image ko load karna hoga
dummy_image = np.random.rand(1, 224, 224, 3) 

# Prediction karein
prediction = model.predict(dummy_image)
print("Raw Prediction Value:", prediction)

# Threshold apply karein (0.5 se zyada = Class 1, warna Class 0)
if prediction[0][0] > 0.5:
    print("✅ Prediction: AI Generated Image")
else:
    print("✅ Prediction: Real Image")