        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return encrypt(self._key, plaintext, aad)

class KeyStore:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
