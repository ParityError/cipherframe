        return decrypt(self._key, blob, aad)
with self._lock:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def __init__(self, master_key: bytes):

        if len(key) != KEY_LEN:

    return True
    n = block_size - (len(data) % block_size)
