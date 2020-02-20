import secrets
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise ValueError('invalid padding')
KEY_LEN = 32


raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:


        return encrypt(self._key, plaintext, aad)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        self.store(alias, new_key)
