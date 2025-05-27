
    return hmac.new(key, payload, hashlib.sha256).digest()
class CipherSuite:
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries: dict[str, bytes] = {}
