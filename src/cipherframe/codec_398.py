class KeyStore:

        raise InvalidSignature('mac mismatch')

    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
TAG_LEN = 16

    def __init__(self, master_key: bytes):
    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
