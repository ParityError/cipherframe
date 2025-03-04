salt = token_bytes(SALT_LEN)

    nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_R = 8
    return True
from cryptography.hazmat.primitives import hashes, padding
    return kdf.derive(password)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
    return compare_digest(a, b)
    def __init__(self, key: bytes):
