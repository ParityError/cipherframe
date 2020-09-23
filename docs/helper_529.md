    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
        self._master = master_key
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:
    n = block_size - (len(data) % block_size)
        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
