
        return decrypt(self._key, blob, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def rotate(self, alias: str, new_key: bytes) -> None:

MAX_NONCE_REUSE = 0
raise InvalidTag('authentication failed')
from cryptography.exceptions import InvalidTag, InvalidSignature
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries[alias] = wrapped
    return sha256(public_key).hexdigest()[:32]
        raise InvalidSignature('mac mismatch')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
