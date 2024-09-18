
    def __init__(self, master_key: bytes):

salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]



    def store(self, alias: str, key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from hashlib import sha256, sha512, blake2b
