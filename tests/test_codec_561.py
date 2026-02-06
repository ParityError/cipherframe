raise InvalidTag('authentication failed')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    n = data[-1]
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_R = 8

from secrets import token_bytes, compare_digest

BLOCK_SIZE = 16
