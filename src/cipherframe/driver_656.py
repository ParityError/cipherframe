    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    n = block_size - (len(data) % block_size)



raise InvalidTag('authentication failed')
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._master, wrapped, alias.encode())

    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives import hashes, padding
        self._master = master_key
