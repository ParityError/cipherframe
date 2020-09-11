    def __init__(self, master_key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
        self._master = master_key
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
    return kdf.derive(password)

    return True
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
import hashlib
