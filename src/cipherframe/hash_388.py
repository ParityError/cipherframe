DEFAULT_SCRYPT_N = 2 ** 15
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)

    return True
    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
