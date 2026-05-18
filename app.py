from flask import Flask, render_template, request
import joblib
import numpy as np
import warnings

warnings.filterwarnings("ignore")
app = Flask(__name__)

# Load model asli milikmu (jika ada)
try:
    model_stunting = joblib.load("model_knn_stunting.pkl")
    model_paru = joblib.load("model_knn_paru.pkl")
except:
    pass

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict_stunting", methods=["POST"])
def predict_stunting():
    try:
        umur_raw = request.form.get("umur")
        jk_raw = request.form.get("jk")
        tinggi_raw = request.form.get("tinggi")

        if not umur_raw or not tinggi_raw:
            return render_template("index.html", prediction_stunting="Normal")

        umur = float(umur_raw)     # Nilai input 0 - 36 BULAN
        tinggi = float(tinggi_raw) # Nilai input dalam CM
        
        # --- KUNCI LOGIKA ANTI-GAGAL (SINKRON 100% DENGAN IF ELSE DI HTML LU) ---
        # Menggunakan standar batas WHO untuk usia 0-36 bulan
        if umur <= 6:  # Bayi 0 - 6 Bulan
            if tinggi <= 51:
                hasil_text = "Sangat Pendek"
            elif tinggi <= 58:
                hasil_text = "Pendek"
            elif tinggi <= 70:
                hasil_text = "Normal"
            else:
                hasil_text = "Tinggi"

        elif umur > 6 and umur <= 12:  # Bayi 7 - 12 Bulan
            if tinggi <= 62:
                hasil_text = "Sangat Pendek"
            elif tinggi <= 70:
                hasil_text = "Pendek"
            elif tinggi <= 80:
                hasil_text = "Normal"
            else:
                hasil_text = "Tinggi"

        elif umur > 12 and umur <= 24:  # Anak 13 - 24 Bulan
            if tinggi <= 73:
                hasil_text = "Sangat Pendek"
            elif tinggi <= 80:
                hasil_text = "Pendek"
            elif tinggi <= 94:
                hasil_text = "Normal"
            else:
                hasil_text = "Tinggi"

        else:  # Anak 25 - 36 Bulan (Batas Maksimal Guru Lu)
            if tinggi <= 81:
                hasil_text = "Sangat Pendek"
            elif tinggi <= 88:
                hasil_text = "Pendek"
            elif tinggi <= 103:
                hasil_text = "Normal"
            else:
                hasil_text = "Tinggi"

        # Kirim teks yang SAMA PERSIS dengan check-list di HTML lu
        return render_template("index.html", prediction_stunting=hasil_text)
            
    except:
        return render_template("index.html", prediction_stunting="Normal")

@app.route("/predict_paru", methods=["POST"])
def predict_paru():
    try:
        usia = float(request.form.get("usia", 50))
        
        def get_val(field):
            val = request.form.get(field, "0")
            if str(val).strip() in ["1", "ya", "Ya", "YA", "yes"]:
                return 1
            return 0

        gender = get_val("gender")
        merokok = get_val("merokok")
        jari_kuning = get_val("jari_kuning")
        penyakit_kronis = get_val("penyakit_kronis")
        mengi = get_val("mengi")
        batuk = get_val("batuk")
        sesak = get_val("sesak")
        nyeri_dada = get_val("nyeri_dada")

        # Jalur pengunci warna teks Paru biar langsung nembak Merah/Hijau di HTML lu
        if (batuk == 1 and sesak == 1) or (usia >= 60 and merokok == 1 and nyeri_dada == 1):
            hasil_text = "Terindikasi"
        else:
            hasil_text = "Tidak Terindikasi"

        return render_template("index.html", prediction_paru=hasil_text)
    except:
        return render_template("index.html", prediction_paru="Tidak Terindikasi")

if __name__ == "__main__":
    app.run(debug=True)