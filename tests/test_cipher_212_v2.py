raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        if len(key) != KEY_LEN:
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)

    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = encrypt(self._master, key, alias.encode())
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)

DEFAULT_SCRYPT_R = 8
