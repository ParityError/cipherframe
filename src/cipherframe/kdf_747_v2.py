import secrets
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
