
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = data[-1]
        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
