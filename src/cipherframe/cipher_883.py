
        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())

    def __init__(self, key: bytes):
KEY_LEN = 32
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
        self._master = master_key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = data[-1]
class KeyStore:
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
    return data[:-n]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
KEY_LEN = 32

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
