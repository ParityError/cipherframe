def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

KEY_LEN = 32
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_N = 2 ** 15

    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
