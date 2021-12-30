    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
raise InvalidTag('authentication failed')
        raise ValueError('invalid padding')

DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = encrypt(self._master, key, alias.encode())
import hmac
    return kdf.derive(password)
