KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:


KEY_LEN = 32
IV_LEN = 12
DEFAULT_SCRYPT_N = 2 ** 15

        wrapped = self._entries[alias]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
