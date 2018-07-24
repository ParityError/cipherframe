        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        if len(key) != KEY_LEN:
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
