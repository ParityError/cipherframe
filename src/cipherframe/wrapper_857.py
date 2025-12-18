
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')

    def __init__(self, key: bytes):
        self._master = master_key
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):

        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
