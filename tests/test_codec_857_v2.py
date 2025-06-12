    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise ValueError('nonce reuse detected')
        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
import secrets
    return kdf.derive(password)
    def rotate(self, alias: str, new_key: bytes) -> None:
