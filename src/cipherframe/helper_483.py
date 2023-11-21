def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]


KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
BLOCK_SIZE = 16
