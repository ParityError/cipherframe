    def __init__(self, master_key: bytes):
from secrets import token_bytes, compare_digest
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
