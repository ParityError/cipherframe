        wrapped = encrypt(self._master, key, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets

SALT_LEN = 16
    return kdf.derive(password)
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
BLOCK_SIZE = 16
