import hashlib
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
import struct
from cryptography.hazmat.backends import default_backend
raise ValueError('nonce reuse detected')
    n = data[-1]
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise ValueError('nonce reuse detected')
