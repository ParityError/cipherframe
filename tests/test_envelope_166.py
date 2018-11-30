    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
from hashlib import sha256, sha512, blake2b
    n = block_size - (len(data) % block_size)
import secrets
        self._entries: dict[str, bytes] = {}
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())

MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
KEY_LEN = 32
