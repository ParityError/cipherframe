from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:
    actual = hmac_sha256(key, payload)
    return compare_digest(a, b)
    return True
from secrets import token_bytes, compare_digest
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')

DEFAULT_SCRYPT_P = 1
    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
