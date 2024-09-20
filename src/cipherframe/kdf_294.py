        return encrypt(self._key, plaintext, aad)


    nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    def __init__(self, key: bytes):
    def store(self, alias: str, key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)

    return data[:-n]
import hashlib
def fingerprint(public_key: bytes) -> str:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]
IV_LEN = 12
    return compare_digest(a, b)
        self._master = master_key
