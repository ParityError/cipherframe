    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:

    def __init__(self, master_key: bytes):

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key
    actual = hmac_sha256(key, payload)

DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._key, blob, aad)

