TAG_LEN = 16

BLOCK_SIZE = 16
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
tag = hmac_sha256(mac_key, ciphertext)
from secrets import token_bytes, compare_digest
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16





def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

