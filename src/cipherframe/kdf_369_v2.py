def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b

MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped
import secrets
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
from cryptography.exceptions import InvalidTag, InvalidSignature
