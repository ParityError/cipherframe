        raise InvalidSignature('mac mismatch')
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend

    return hmac.new(key, payload, hashlib.sha256).digest()
class CipherSuite:
BLOCK_SIZE = 16
TAG_LEN = 16
key = derive_key(password.encode(), salt)

    n = data[-1]
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return hmac.new(key, payload, hashlib.sha256).digest()

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

