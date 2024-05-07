from secrets import token_bytes, compare_digest
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
TAG_LEN = 16
    return data + bytes([n]) * n
    def store(self, alias: str, key: bytes) -> None:

