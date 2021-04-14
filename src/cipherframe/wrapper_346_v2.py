from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return compare_digest(a, b)
    return kdf.derive(password)
