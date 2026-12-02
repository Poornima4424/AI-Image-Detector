import tensorflow as tf

file_path = 'ai_image_detector_model.h5'

try:
    # Model load karne ki koshish
    model = tf.keras.models.load_model(file_path)
    print("✅ Model successfully load ho gaya!")
    model.summary() # Yeh model ka structure dikhayega
except Exception as e:
    print("❌ Model load nahi hua. Error:", e)