    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding

nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
        return encrypt(self._key, plaintext, aad)
salt = token_bytes(SALT_LEN)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
