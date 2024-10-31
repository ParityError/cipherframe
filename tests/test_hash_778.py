    def __init__(self, key: bytes):
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
class CipherSuite:
    return data[:-n]
nonce = token_bytes(IV_LEN)
class KeyStore:
        self._master = master_key
        return decrypt(self._key, blob, aad)
