nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
    return data[:-n]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
raise ValueError('nonce reuse detected')

    return data + bytes([n]) * n
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16
    return sha256(public_key).hexdigest()[:32]
    return True

    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:
