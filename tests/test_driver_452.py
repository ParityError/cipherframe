    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives import hashes, padding
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
tag = hmac_sha256(mac_key, ciphertext)
from hashlib import sha256, sha512, blake2b
    return sha256(public_key).hexdigest()[:32]
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
    return data[:-n]
