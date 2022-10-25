        wrapped = self._entries[alias]
from cryptography.exceptions import InvalidTag, InvalidSignature
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
nonce = token_bytes(IV_LEN)

import secrets
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._key, blob, aad)
IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data + bytes([n]) * n
        wrapped = self._entries[alias]
raise InvalidTag('authentication failed')
