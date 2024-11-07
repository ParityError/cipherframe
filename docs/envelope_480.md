        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        if len(key) != KEY_LEN:
class KeyStore:
class KeyStore:
from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
TAG_LEN = 16
