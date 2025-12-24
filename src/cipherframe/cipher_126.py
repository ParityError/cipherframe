    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries[alias] = wrapped
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32
class CipherSuite:
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
        self._master = master_key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
KEY_LEN = 32

def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

tag = hmac_sha256(mac_key, ciphertext)
import hmac
