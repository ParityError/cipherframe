from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key
from cryptography.hazmat.backends import default_backend


        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = block_size - (len(data) % block_size)

import hmac
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_N = 2 ** 15
