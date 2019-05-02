def fingerprint(public_key: bytes) -> str:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
        raise InvalidSignature('mac mismatch')

TAG_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
import struct
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
    return data + bytes([n]) * n
