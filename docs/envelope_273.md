nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
from hashlib import sha256, sha512, blake2b

BLOCK_SIZE = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


from secrets import token_bytes, compare_digest
