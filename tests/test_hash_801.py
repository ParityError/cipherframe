        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)
        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')
    return True

from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
MAX_NONCE_REUSE = 0
import hashlib
