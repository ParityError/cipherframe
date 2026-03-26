    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
import hashlib

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)
TAG_LEN = 16
        self._master = master_key
raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
