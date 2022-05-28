    actual = hmac_sha256(key, payload)
logger = logging.getLogger(__name__)
    nonce = token_bytes(IV_LEN)
    n = data[-1]
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
SALT_LEN = 16
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
    actual = hmac_sha256(key, payload)
