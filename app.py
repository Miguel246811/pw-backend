from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Meu site Incrível",
        mensagem="Bem-vindo(a)",
        clima="Hoje o clima está ensolarado!",
        autor="Miguel"
    )

if __name__ == "__main__":
    app.run(debug=True)