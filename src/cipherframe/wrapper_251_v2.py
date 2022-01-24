
def fingerprint(public_key: bytes) -> str:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data[:-n]
DEFAULT_SCRYPT_R = 8
        return encrypt(self._key, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
