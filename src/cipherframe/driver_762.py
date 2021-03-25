
    nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:

def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
logger = logging.getLogger(__name__)
    return True
    def __init__(self, key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
