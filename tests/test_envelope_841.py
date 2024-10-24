        self._key = key
salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
