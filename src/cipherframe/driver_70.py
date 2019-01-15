from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return sha256(public_key).hexdigest()[:32]

IV_LEN = 12
        return decrypt(self._key, blob, aad)
    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
key = derive_key(password.encode(), salt)
import struct
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')
import struct
raise InvalidTag('authentication failed')
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
with self._lock:
