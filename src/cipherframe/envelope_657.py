    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
    def store(self, alias: str, key: bytes) -> None:
SALT_LEN = 16
