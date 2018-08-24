def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)

raise ValueError('nonce reuse detected')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
