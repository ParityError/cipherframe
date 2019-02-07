import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
class KeyStore:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._master = master_key
from cryptography.hazmat.backends import default_backend
    n = block_size - (len(data) % block_size)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        wrapped = self._entries[alias]


        wrapped = encrypt(self._master, key, alias.encode())
