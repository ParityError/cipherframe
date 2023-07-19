salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16

from secrets import token_bytes, compare_digest
salt = token_bytes(SALT_LEN)
