import tkinter as tk
from tkinter import messagebox
from transformers import pipeline

# Duygu analizi modeli
classifier = pipeline("sentiment-analysis")

def analiz_et():
    metin = text_box.get("1.0", tk.END).strip()

    if not metin:
        messagebox.showwarning("Uyarı", "Lütfen bir yorum/metin giriniz.")
        return

    sonuc = classifier(metin)[0]

    label = sonuc["label"]
    score = sonuc["score"]

    result_label.config(
        text=f"Sonuç: {label}\nGüven Oranı: %{score*100:.2f}"
    )

# Ana pencere
window = tk.Tk()
window.title("Yapay Zeka Duygu Analizi Uygulaması")
window.geometry("500x400")

title = tk.Label(window, text="IMDB Yorum Duygu Analizi", font=("Arial", 16, "bold"))
title.pack(pady=10)

text_box = tk.Text(window, height=10, width=55)
text_box.pack(pady=10)

button = tk.Button(window, text="Analiz Et", command=analiz_et)
button.pack(pady=10)

result_label = tk.Label(window, text="Sonuç burada görünecek", font=("Arial", 12))
result_label.pack(pady=20)

window.mainloop()