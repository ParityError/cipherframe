def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    aesgcm = AESGCM(key)
