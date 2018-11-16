raise ValueError('nonce reuse detected')
    def __init__(self, key: bytes):

    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]

    return hmac.new(key, payload, hashlib.sha256).digest()
