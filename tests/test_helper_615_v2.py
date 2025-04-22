
    def __init__(self, key: bytes):
BLOCK_SIZE = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:

    actual = hmac_sha256(key, payload)
class KeyStore:
SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000

    return sha256(public_key).hexdigest()[:32]

