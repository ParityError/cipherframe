import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32
    n = data[-1]
    aesgcm = AESGCM(key)
