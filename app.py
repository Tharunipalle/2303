try:
    import streamlit as st
    from PIL import Image
    import numpy as np
    import cv2
    

st.title("StyleSense AI 👗")

st.write("Upload your photo to get fashion recommendations")

uploaded_file = st.file_uploader("Upload Image", type=["jpg","png","jpeg"])

gender = st.selectbox("Select Gender", ["Male","Female"])
occasion = st.selectbox("Select Occasion", ["Casual","Formal","Party"])

if uploaded_file:

    image = Image.open(uploaded_file)
    st.image(image)

    img_array = np.array(image)

    skin_tone = detect_skin_tone(img_array)

    st.write("Detected Skin Tone:", skin_tone)

    if st.button("Generate Style Recommendation"):

        result = generate_recommendation(skin_tone, gender, occasion)

        st.subheader("AI Fashion Suggestions")
        st.write(result)