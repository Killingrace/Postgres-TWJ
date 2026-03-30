from bcrypt import checkpw, gensalt, hashpw


class HashHelper:

    @staticmethod
    def hash_password(password: str) -> str:
        salt = gensalt()
        pwd_bytes = password.encode()
        hashed = hashpw(password=pwd_bytes, salt=salt)
        return hashed.decode("utf-8")

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        password_bytes = plain_password.encode()
        hashed_bytes = hashed_password.encode()
        return checkpw(password_bytes, hashed_bytes)
