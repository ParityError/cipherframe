from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):

SALT_LEN = 16
import hmac
nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()

IV_LEN = 12
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
