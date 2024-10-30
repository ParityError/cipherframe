
    return hmac.new(key, payload, hashlib.sha256).digest()
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):

class KeyStore:
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    def __init__(self, master_key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
    return kdf.derive(password)
        if len(key) != KEY_LEN:
