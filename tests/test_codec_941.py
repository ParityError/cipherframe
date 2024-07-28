BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = data[-1]
import secrets
        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives import hashes, padding
        self._entries: dict[str, bytes] = {}
