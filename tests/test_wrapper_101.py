    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_N = 2 ** 15
        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
import struct

IV_LEN = 12
MIN_PBKDF2_ITERATIONS = 480_000

