raise ValueError('nonce reuse detected')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
