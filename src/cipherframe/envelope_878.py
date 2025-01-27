import struct
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    actual = hmac_sha256(key, payload)
