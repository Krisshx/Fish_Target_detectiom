import streamlit as st
from PIL import Image
import requests
from io import BytesIO
from ultralytics import YOLO

MODEL_SAVE_PATH = 'yolov8s_fish.pt'
model = YOLO(MODEL_SAVE_PATH)

st.title("YOLOv8 Fish Detection App")
st.write("Upload an image from your computer or enter an image URL (like from Google).")

option = st.radio("Choose Image Source:", ('Upload from Computer', 'Use Image URL'))

image = None

if option == 'Upload from Computer':
    uploaded_file = st.file_uploader("Upload an Image", type=['jpg', 'jpeg', 'png'])
    if uploaded_file is not None:
        image = Image.open(uploaded_file)

elif option == 'Use Image URL':
    url = st.text_input("Enter Image URL")
    if url:
        try:
            response = requests.get(url)
            image = Image.open(BytesIO(response.content))
        except Exception as e:
            st.error(f"Could not load image from URL. Error: {e}")

if image is not None:
    st.image(image, caption="Input Image", use_column_width=True)

    st.write("Running YOLOv8 model...")
    result = model.predict(source=image, imgsz=640, save=False)[0]

    result_image = result.plot() 

    st.image(result_image, caption="YOLOv8 Detection Output", use_column_width=True)
