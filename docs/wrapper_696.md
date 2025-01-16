        raise ValueError('invalid padding')



def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
