        raise ValueError('invalid padding')
    return True
DEFAULT_SCRYPT_R = 8
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
from cryptography.exceptions import InvalidTag, InvalidSignature
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
