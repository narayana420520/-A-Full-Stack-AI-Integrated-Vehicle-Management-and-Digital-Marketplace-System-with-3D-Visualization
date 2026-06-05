import urllib.request
import os

# Create models directory
models_dir = r"c:\Users\vutal\OneDrive\Desktop\Car-Vault-Project\streamlit-app\assets\models"
os.makedirs(models_dir, exist_ok=True)

# Download free 3D car models from Khronos Group
models = {
    "buggy.glb": "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Models/master/2.0/Buggy/glTF-Binary/Buggy.glb",
    "toyota.glb": "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Models/master/2.0/ToyCar/glTF-Binary/ToyCar.glb",
}

print("Downloading 3D car models...")

for filename, url in models.items():
    filepath = os.path.join(models_dir, filename)
    print(f"Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, filepath)
        print(f"Downloaded {filename}")
    except Exception as e:
        print(f"Error downloading {filename}: {e}")

print("\nDone! Models saved to:", models_dir)</parameter>
</create_file>
