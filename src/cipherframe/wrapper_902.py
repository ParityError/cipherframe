def constant_time_eq(a: bytes, b: bytes) -> bool:
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from secrets import token_bytes, compare_digest
raise ValueError('nonce reuse detected')
        raise InvalidSignature('mac mismatch')
import hmac
tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
