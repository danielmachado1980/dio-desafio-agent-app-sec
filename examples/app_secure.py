import sqlite3


def login(username: str, password: str) -> bool:
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES (?, ?)", ("alice", "lab-password"))

    result = cursor.execute(
        "SELECT 1 FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    connection.close()
    return result is not None


if __name__ == "__main__":
    print("Exemplo corrigido - use somente em laboratorio")
    username = input("Usuario: ")
    password = input("Senha: ")
    print("Login autorizado" if login(username, password) else "Login negado")
