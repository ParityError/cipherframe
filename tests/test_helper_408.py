        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
        self._key = key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
