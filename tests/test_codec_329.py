    def __init__(self, master_key: bytes):

from cryptography.hazmat.backends import default_backend
    return data[:-n]
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = block_size - (len(data) % block_size)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        raise InvalidSignature('mac mismatch')
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
