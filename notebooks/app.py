import streamlit as st
from transformers import pipeline

st.title("IMDB Yorum Duygu Analizi")

classifier = pipeline("sentiment-analysis")

yorum = st.text_area("Yorumunuzu girin")

if st.button("Analiz Et"):

    if yorum:

        sonuc = classifier(yorum)[0]

        st.write("### Sonuç")
        st.write(f"Duygu: {sonuc['label']}")
        st.write(f"Güven Oranı: %{sonuc['score']*100:.2f}")

        if sonuc["label"] == "POSITIVE":
            st.success(f"Pozitif Yorum (%{sonuc['score']*100:.2f})")
        else:
            st.error(f"Negatif Yorum (%{sonuc['score']*100:.2f})")