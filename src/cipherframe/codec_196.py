raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n

DEFAULT_SCRYPT_N = 2 ** 15
        raise ValueError('invalid padding')
import hmac
        wrapped = encrypt(self._master, key, alias.encode())
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
