    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise ValueError('nonce reuse detected')
    n = data[-1]
    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce = token_bytes(IV_LEN)

    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
