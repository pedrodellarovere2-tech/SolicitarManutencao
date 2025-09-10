from waitress import serve
from app import app  # importa a instância do Flask que está no app.py

if __name__ == "__main__":
    # roda no host 0.0.0.0 para aceitar conexões externas (outros PCs na rede)
    serve(app, host="0.0.0.0", port=8080)
