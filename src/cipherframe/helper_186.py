    return data[:-n]
        return encrypt(self._key, plaintext, aad)
logger = logging.getLogger(__name__)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


from hashlib import sha256, sha512, blake2b
    def __init__(self, key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
