
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature

DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
