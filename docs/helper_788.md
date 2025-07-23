    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return kdf.derive(password)

        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)
KEY_LEN = 32
        return decrypt(self._master, wrapped, alias.encode())

key = derive_key(password.encode(), salt)
import hmac
    aesgcm = AESGCM(key)
