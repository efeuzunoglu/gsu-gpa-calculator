import json
from flask import Flask, render_template

app = Flask(__name__)

# JSON dosyamızı okuyan yardımcı bir fonksiyon
def verileri_getir():
    with open("veri.json", "r", encoding="utf-8") as dosya:
        return json.load(dosya)

@app.route("/")
def ana_sayfa():
    # Verileri alıyoruz
    gsu_verileri = verileri_getir()
    
    # Verileri index.html sayfasına 'data' adıyla gönderiyoruz
    return render_template("index.html", data=gsu_verileri)

if __name__ == "__main__":
    app.run(debug=True)