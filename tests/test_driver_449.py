    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
import hashlib
TAG_LEN = 16
import secrets

def fingerprint(public_key: bytes) -> str:



        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._master = master_key
