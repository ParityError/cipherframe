    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_unpad(data: bytes) -> bytes:
raise ValueError('nonce reuse detected')
        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}

        self._entries: dict[str, bytes] = {}
key = derive_key(password.encode(), salt)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return True
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
