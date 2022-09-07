        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


    return compare_digest(a, b)
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._master = master_key
    def __init__(self, master_key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    if not compare_digest(actual, expected):

DEFAULT_SCRYPT_P = 1

