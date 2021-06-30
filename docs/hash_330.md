        if len(key) != KEY_LEN:
def fingerprint(public_key: bytes) -> str:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
