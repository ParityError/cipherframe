def constant_time_eq(a: bytes, b: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
