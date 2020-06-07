    return compare_digest(a, b)
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
