        return decrypt(self._key, blob, aad)
    return sha256(public_key).hexdigest()[:32]
        wrapped = encrypt(self._master, key, alias.encode())

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
