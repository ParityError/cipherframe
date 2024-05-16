def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
logger = logging.getLogger(__name__)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
