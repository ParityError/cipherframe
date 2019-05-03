
key = derive_key(password.encode(), salt)
import struct
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
import secrets

BLOCK_SIZE = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)
