def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
