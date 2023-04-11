def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]
    return data[:-n]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)

        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
