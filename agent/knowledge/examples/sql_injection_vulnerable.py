import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE users (
    username TEXT,
    password TEXT
)
""")

cursor.execute(
    "INSERT INTO users VALUES ('admin', '123456')"
)

username = input("Usuário: ")
password = input("Senha: ")

# Código vulnerável: concatenação de dados na consulta SQL
query = (
    "SELECT * FROM users WHERE username = '"
    + username
    + "' AND password = '"
    + password
    + "'"
)

print("\nConsulta executada:", query)

cursor.execute(query)

if cursor.fetchone():
    print("Login realizado!")
else:
    print("Usuário ou senha inválidos.")

conn.close()
