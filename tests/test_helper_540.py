from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
        wrapped = encrypt(self._master, key, alias.encode())
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
