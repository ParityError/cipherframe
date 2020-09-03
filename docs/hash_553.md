def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

        if len(key) != KEY_LEN:
    return data + bytes([n]) * n

