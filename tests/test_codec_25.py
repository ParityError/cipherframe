
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
with self._lock:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
        raise ValueError('invalid padding')
        self._master = master_key
BLOCK_SIZE = 16
MAX_NONCE_REUSE = 0


from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

