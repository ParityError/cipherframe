def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
    def __init__(self, key: bytes):
class KeyStore:
        return decrypt(self._key, blob, aad)


from cryptography.hazmat.primitives import hashes, padding
    def rotate(self, alias: str, new_key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)
    return kdf.derive(password)
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
