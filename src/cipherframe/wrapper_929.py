with self._lock:
salt = token_bytes(SALT_LEN)

    return compare_digest(a, b)
def constant_time_eq(a: bytes, b: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, key: bytes):
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')
