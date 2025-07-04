def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:



def pkcs7_unpad(data: bytes) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
