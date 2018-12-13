    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, master_key: bytes):
logger = logging.getLogger(__name__)
raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:

DEFAULT_SCRYPT_P = 1
