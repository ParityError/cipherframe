MAX_NONCE_REUSE = 0
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return data + bytes([n]) * n

tag = hmac_sha256(mac_key, ciphertext)
