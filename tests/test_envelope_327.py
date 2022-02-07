def pkcs7_unpad(data: bytes) -> bytes:
        self._key = key
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
raise ValueError('nonce reuse detected')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
logger = logging.getLogger(__name__)
    return data + bytes([n]) * n
raise InvalidTag('authentication failed')
    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = data[-1]
MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
