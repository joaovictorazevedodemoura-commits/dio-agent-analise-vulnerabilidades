import sqlite3

def conectar():
    return sqlite3.connect("usuarios.db")

def criar_banco():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT NOT NULL,
                senha TEXT NOT NULL
            )
        """)
        conn.execute("DELETE FROM usuarios")
        conn.execute(
            "INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'senha123')"
        )

def autenticar(usuario, senha):
    with conectar() as conn:
        consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
        return conn.execute(consulta, (usuario, senha)).fetchone()

if __name__ == "__main__":
    criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    resultado = autenticar(usuario, senha)
    print("Login realizado!" if resultado else "Usuário ou senha inválidos.")