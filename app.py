import os

from flask import Flask, render_template
from notifications import numero_whatsapp


app = Flask(__name__)
app.secret_key = "cambia-questa-chiave-con-una-stringa-lunga-e-casuale"


@app.context_processor
def inject_whatsapp():
    return {"whatsapp_phone": numero_whatsapp()}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/servizi")
def servizi():
    return render_template("servizi.html")


@app.route("/chi-siamo")
def chi_siamo():
    return render_template("chi_siamo.html")


@app.route("/pulizie-condomini")
def pulizie_condomini():
    return render_template("servizi/pulizie_condomini.html")


@app.route("/pulizie-uffici")
def pulizie_uffici():
    return render_template("servizi/pulizie_uffici.html")


@app.route("/pulizie-esterni")
def pulizie_esterni():
    return render_template("servizi/pulizie_esterni.html")


@app.route("/pulizie-interni")
def pulizie_interni():
    return render_template("servizi/pulizie_interni.html")


@app.route("/pannelli-solari")
def pannelli_solari():
    return render_template("servizi/pannelli_solari.html")


@app.route("/vetrate")
def vetrate():
    return render_template("servizi/vetrate.html")


@app.route("/sanificazioni")
def sanificazioni():
    return render_template("servizi/sanificazioni.html")


@app.route("/bnb-case-vacanze")
def bnb_case_vacanze():
    return render_template("servizi/bnb_case_vacanze.html")


@app.route("/contatti")
def contatti():
    return render_template("contatti.html")


@app.route("/lavora-con-noi")
def lavora_con_noi():
    return render_template("lavora_con_noi.html")


@app.route("/grazie")
def grazie():
    return render_template("grazie.html")


@app.route("/controllo-foto")
def controllo_foto():
    cartella = os.path.join(app.root_path, "static", "img")

    foto = []

    if os.path.exists(cartella):
        for nome_file in sorted(os.listdir(cartella)):
            if nome_file.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                foto.append(nome_file)

    immagini = "".join(
        f"""
        <div style="margin-bottom:30px;">
            <p><strong>{nome}</strong></p>
            <img src="/static/img/{nome}" alt="{nome}" style="max-width:600px;">
        </div>
        """
        for nome in foto
    )

    return f"""
    <h1>Controllo foto in static/img</h1>
    <p>Se sotto vedi le immagini, i file e il percorso sono corretti.</p>
    {immagini}
    """


if __name__ == "__main__":
    app.run(debug=True)