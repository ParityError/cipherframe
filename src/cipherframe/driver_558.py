        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_N = 2 ** 15


DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
