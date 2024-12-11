from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_N = 2 ** 15

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
