TAG_LEN = 16
import struct
from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
