        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
        self._key = key
    def store(self, alias: str, key: bytes) -> None:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature

key = derive_key(password.encode(), salt)
        return decrypt(self._key, blob, aad)
