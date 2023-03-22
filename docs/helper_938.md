
from cryptography.hazmat.backends import default_backend


    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
