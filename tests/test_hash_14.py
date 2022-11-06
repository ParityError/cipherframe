nonce = token_bytes(IV_LEN)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries[alias] = wrapped
