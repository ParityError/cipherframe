raise InvalidTag('authentication failed')
    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.backends import default_backend

def pkcs7_unpad(data: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
