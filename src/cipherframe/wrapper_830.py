    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
TAG_LEN = 16
import hashlib
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:



def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
