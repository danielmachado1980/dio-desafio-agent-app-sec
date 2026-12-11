import sqlite3


def login(username: str, password: str) -> bool:
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES (?, ?)", ("alice", "lab-password"))

    query = (
        "SELECT 1 FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    result = cursor.execute(query).fetchone()
    connection.close()
    return result is not None


if __name__ == "__main__":
    print("Exemplo intencionalmente vulneravel - use somente em laboratorio")
    username = input("Usuario: ")
    password = input("Senha: ")
    print("Login autorizado" if login(username, password) else "Login negado")
