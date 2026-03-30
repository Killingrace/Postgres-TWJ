from app.core.config import settings
from time import time
import jwt

priv_key = settings.PRIVATE_KEY
pub_key = settings.PUBLIC_KEY
algorithm = settings.ALGORITHM



class AuthHandler:

    @staticmethod
    def create_token(
        user_id: int,
        token_type: str,
        exp_time: int,
    ) -> str:
        payload = {
            "user_id": user_id,
            "token_type": token_type,
            "iat": time(),
            "exp": time() + exp_time
        }

        token = jwt.encode(
            payload=payload,
            key=priv_key,
            algorithm=algorithm
        )
        return token
    
    @staticmethod
    def decode_token(token: str) -> dict | None:
        try:
            decoded_token = jwt.decode(
                jwt=token,
                key=pub_key,
                algorithms=[algorithm]
            )
            return decoded_token if decoded_token["exp"] >= time() else None
        except:
            return None