    return AESGCM(key).decrypt(nonce, ct, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')
    n = data[-1]

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
SALT_LEN = 16
MAX_NONCE_REUSE = 0
