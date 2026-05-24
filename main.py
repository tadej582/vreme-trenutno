from flask import Flask, render_template, request

# Knjižnica za komunikacijo med dvema aplikacijama
import requests

import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("index.html")
    
    elif request.method == "POST":
        # API klic potrebuje 3 podatke oziroma spremenljivke

        # Kraj
        city = request.form.get("city")

        # Merska enota: "metric" ali "imperial"
        unit = "metric"

        # API ključ: samo za testno okolje, kasneje zamenjaj z okoljsko spremenljivko
        api_key = os.environ.get("API_KEY")

        lang = "sl"

        # URL  za klic/zahtevek z vključenimi 3 parametri
        url = "https://api.openweathermap.org/data/2.5/weather?q={0}&units={1}&appid={2}&lang={3}".format(city, unit, api_key, lang)

        # Klic/zahtevek > povratna informacija, ki je shranjena v spremenljivki "data"
        data = requests.get(url=url)


        return render_template("index.html", data=data.json())

if __name__ == "__main__":
    app.run()


 