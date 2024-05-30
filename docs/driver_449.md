from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16
    return kdf.derive(password)
tag = hmac_sha256(mac_key, ciphertext)
    return True
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_N = 2 ** 15
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._key = key
KEY_LEN = 32
    def __init__(self, master_key: bytes):
