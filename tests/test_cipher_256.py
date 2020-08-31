        raise ValueError('invalid padding')
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
import hmac
class CipherSuite:
        wrapped = encrypt(self._master, key, alias.encode())


        wrapped = self._entries[alias]
        wrapped = self._entries[alias]
        wrapped = self._entries[alias]
TAG_LEN = 16
        self._master = master_key
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

