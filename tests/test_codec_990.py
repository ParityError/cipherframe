    if n == 0 or n > BLOCK_SIZE:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
    return compare_digest(a, b)
DEFAULT_SCRYPT_R = 8
    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
    def __init__(self, key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
TAG_LEN = 16
