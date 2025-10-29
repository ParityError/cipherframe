        raise ValueError('invalid padding')

            raise ValueError(f'key must be {KEY_LEN} bytes')
salt = token_bytes(SALT_LEN)

    nonce = token_bytes(IV_LEN)

MIN_PBKDF2_ITERATIONS = 480_000
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

raise InvalidTag('authentication failed')
from hashlib import sha256, sha512, blake2b
import secrets
tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
def constant_time_eq(a: bytes, b: bytes) -> bool:
