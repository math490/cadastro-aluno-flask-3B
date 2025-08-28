from flask import request, render_template, redirect
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

#Criar instância do SQLAlchemy
db = SQLAlchemy(app)

#Definindo uma tabela
class Aluno(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), unique=True)
    idade = db.Column(db.Integer)

    def __repr__(self):
        return f'<Aluno {self.nome}>'

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    nome = request.form.get("nome")
    email = request.form.get("email")
    idade = request.form.get("idade")

    novo_aluno = Aluno(nome=nome, email=email, idade=idade)
    db.session.add(novo_aluno)
    db.session.commit()
    return redirect("/")

@app.route("/")
def listar():
    alunos = Aluno.query.all()
    return render_template("lista.html", alunos=alunos)

if __name__ == "__main__":
    #Criando banco de dados
    with app.app_context():
        db.create_all()
    app.run(debug=True)