        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.backends import default_backend

MIN_PBKDF2_ITERATIONS = 480_000
salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:
raise InvalidTag('authentication failed')

from hashlib import sha256, sha512, blake2b


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:

raise InvalidTag('authentication failed')
    return data[:-n]
    if n == 0 or n > BLOCK_SIZE:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
