from cryptography.hazmat.backends import default_backend
MAX_NONCE_REUSE = 0
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

DEFAULT_SCRYPT_P = 1
    n = data[-1]

    return hmac.new(key, payload, hashlib.sha256).digest()



def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
        self._master = master_key
