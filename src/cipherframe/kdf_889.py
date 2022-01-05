    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self.store(alias, new_key)
        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:


class CipherSuite:
