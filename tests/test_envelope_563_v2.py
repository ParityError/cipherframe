        raise InvalidSignature('mac mismatch')
IV_LEN = 12
    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
salt = token_bytes(SALT_LEN)

class KeyStore:
raise ValueError('nonce reuse detected')
    n = block_size - (len(data) % block_size)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
