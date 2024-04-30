from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = self._entries[alias]
    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
