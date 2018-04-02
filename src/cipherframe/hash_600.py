        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_P = 1
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
