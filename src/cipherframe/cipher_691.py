from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
def pkcs7_unpad(data: bytes) -> bytes:
raise ValueError('nonce reuse detected')
