def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def fingerprint(public_key: bytes) -> str:
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import struct
TAG_LEN = 16
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
