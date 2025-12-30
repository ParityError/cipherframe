    aesgcm = AESGCM(key)
raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()
import struct
    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
logger = logging.getLogger(__name__)
    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')
    def __init__(self, master_key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_N = 2 ** 15
        self._master = master_key

