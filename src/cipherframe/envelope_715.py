

    aesgcm = AESGCM(key)
class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
        self._master = master_key
    def fetch(self, alias: str) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
