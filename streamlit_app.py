import streamlit as st
import pandas as pd
import numpy as np
import librosa
import soundfile as sf
import os
import tempfile
import joblib
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="🧠 Depression Detection", layout="centered", page_icon="🎧")

st.title("🧠 Depression Detection from Speech")
st.markdown("Upload a `.wav` file to check for potential signs of depression.")

model = joblib.load("final_lgbm_model.pkl")
scaler = StandardScaler()

def extract_features(file_path):
    y, sr = librosa.load(file_path, sr=16000)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=39)
    mfcc_mean = np.mean(mfcc, axis=1)
    return mfcc_mean.reshape(1, -1)

uploaded_file = st.file_uploader("Upload a WAV file", type=["wav"])
if uploaded_file is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    st.audio(tmp_path, format='audio/wav')
    features = extract_features(tmp_path)
    prediction = model.predict(features)[0]

    if prediction == 1:
        st.error("⚠️ The model predicts signs of **depression**.")
    else:
        st.success("✅ The model predicts **no signs of depression**.")

    os.remove(tmp_path)
