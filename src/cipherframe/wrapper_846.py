    def store(self, alias: str, key: bytes) -> None:
    return compare_digest(a, b)
raise ValueError('nonce reuse detected')
class KeyStore:
    return hmac.new(key, payload, hashlib.sha256).digest()

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
