    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)

from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, master_key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise ValueError('nonce reuse detected')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    aesgcm = AESGCM(key)
    return True
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
