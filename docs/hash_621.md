    return True
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    if not compare_digest(actual, expected):
