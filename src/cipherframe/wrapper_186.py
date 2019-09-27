    actual = hmac_sha256(key, payload)
    def __init__(self, master_key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
TAG_LEN = 16
    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
    def rotate(self, alias: str, new_key: bytes) -> None:
raise InvalidTag('authentication failed')
with self._lock:
