from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
