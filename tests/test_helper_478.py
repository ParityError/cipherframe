DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:
        self._entries: dict[str, bytes] = {}
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_R = 8
    return compare_digest(a, b)
