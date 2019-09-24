            raise ValueError(f'key must be {KEY_LEN} bytes')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from hashlib import sha256, sha512, blake2b
salt = token_bytes(SALT_LEN)
