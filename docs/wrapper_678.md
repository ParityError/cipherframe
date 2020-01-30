def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from secrets import token_bytes, compare_digest
