salt = token_bytes(SALT_LEN)
raise InvalidTag('authentication failed')
    return compare_digest(a, b)
        raise ValueError('invalid padding')
    return kdf.derive(password)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.backends import default_backend
    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
