def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
