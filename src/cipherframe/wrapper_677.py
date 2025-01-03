def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')

    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        self._entries: dict[str, bytes] = {}
    actual = hmac_sha256(key, payload)
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
        wrapped = self._entries[alias]
