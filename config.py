import os

#Configurar o SQLite
class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///alunos.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.urandom(24)