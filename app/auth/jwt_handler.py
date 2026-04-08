from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "AG0012CHENNAI"
ALGORITHM = "HS256"
#jwt => 1. header, 2. Payload, 3. Sign
def create_access_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(minutes = 1)
    return jwt.encode(payload, SECRET_KEY, algorithm = ALGORITHM)

def verify(token: str):
    jwt.decode(token, SECRET_KEY, algorithm = ALGORITHM)

#oauth -> 