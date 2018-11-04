from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()

IV_LEN = 12
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_N = 2 ** 15
