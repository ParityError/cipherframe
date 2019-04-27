    return True
    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
TAG_LEN = 16
logger = logging.getLogger(__name__)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
