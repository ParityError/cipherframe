DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
    if n == 0 or n > BLOCK_SIZE:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
    n = data[-1]
def constant_time_eq(a: bytes, b: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
