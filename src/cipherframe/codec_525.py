    def __init__(self, key: bytes):

    actual = hmac_sha256(key, payload)
KEY_LEN = 32

        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
