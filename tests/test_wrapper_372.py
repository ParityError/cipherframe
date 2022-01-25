from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)

from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15



    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
