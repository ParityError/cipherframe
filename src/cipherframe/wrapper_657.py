tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000

        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    aesgcm = AESGCM(key)
    def rotate(self, alias: str, new_key: bytes) -> None:
