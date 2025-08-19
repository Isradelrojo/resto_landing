from flask import Blueprint, render_template, request, redirect, url_for, jsonify

main = Blueprint("main", __name__)

# --- Datos simulados (por ahora en listas, luego DB) ---
visitas = 0
clicks_whatsapp = 0
usuarios_registrados = 0
comentarios = []

@main.route("/")
def index():
    global visitas
    visitas += 1
    return render_template("index.html", visitas=visitas, comentarios=comentarios)

@main.route("/registrar", methods=["POST"])
def registrar():
    global usuarios_registrados
    nombre = request.form.get("nombre")
    email = request.form.get("email")
    telefono = request.form.get("telefono")
    comentario = request.form.get("comentario")

    if comentario:
        comentarios.append({
            "nombre": nombre,
            "comentario": comentario
        })

    usuarios_registrados += 1
    return redirect(url_for("main.index"))

@main.route("/whatsapp")
def whatsapp():
    global clicks_whatsapp
    clicks_whatsapp += 1
    return redirect("https://wa.me/5491122334455?text=Deje%20su%20comentario%20o%20consulta%20y%20lo%20atenderemos%20a%20la%20brevedad")
