    def rotate(self, alias: str, new_key: bytes) -> None:

nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
class KeyStore:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)

        self._key = key
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
BLOCK_SIZE = 16
        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b
