
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
def constant_time_eq(a: bytes, b: bytes) -> bool:
IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
