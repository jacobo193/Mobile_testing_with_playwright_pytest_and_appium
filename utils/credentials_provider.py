import os
import mysql.connector
from cryptography.fernet import Fernet


class CredentialsProvider:

    def __init__(self):
        self.encryption_key = os.environ.get("ENCRYPTION_KEY")
        self.fernet = Fernet(self.encryption_key.encode())

    def _conection(self):
        return mysql.connector.connect(
            host=os.environ.get("DB_HOST"),
            user=os.environ.get("DB_USER"),
            password=os.environ.get("DB_PASSWORD"),
            database=os.environ.get("DB_NAME"),
        )

    def get_credentials(self, user_key):
        connection = self._conection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT username, password FROM app_users WHERE user_key = %s",
            (user_key,)
        )
        fila = cursor.fetchone()

        cursor.close()
        connection.close()

        if fila is None:
            raise ValueError(f"No se encontraron credenciales para: {user_key}")

        username_cifrado, password_cifrado = fila
        username = self.fernet.decrypt(username_cifrado.encode()).decode()
        password = self.fernet.decrypt(password_cifrado.encode()).decode()

        return username, password