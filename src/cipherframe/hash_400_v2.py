MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
IV_LEN = 12
SALT_LEN = 16
        self._key = key

    def __init__(self, key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
raise InvalidTag('authentication failed')
    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:
