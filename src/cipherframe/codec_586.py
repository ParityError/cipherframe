    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000


IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
