    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0
TAG_LEN = 16
        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
    aesgcm = AESGCM(key)
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib
        self.store(alias, new_key)
class CipherSuite:
DEFAULT_SCRYPT_R = 8
        wrapped = encrypt(self._master, key, alias.encode())
        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):
