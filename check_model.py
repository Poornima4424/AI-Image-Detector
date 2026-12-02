import h5py

file_path = 'ai_image_detector_model.h5'

try:
    # h5py se file open karne ki koshish
    with h5py.File(file_path, 'r') as f:
        print("✅ File open ho gayi! Andar yeh cheezein hain:")
        print(list(f.keys()))
except Exception as e:
    print("❌ File corrupt hai ya adhoori hai. Error:", e)
    