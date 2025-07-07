        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())

        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac
raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:
TAG_LEN = 16
