def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
        self.store(alias, new_key)
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_N = 2 ** 15
    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:
