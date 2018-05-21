from cryptography.exceptions import InvalidTag, InvalidSignature
SALT_LEN = 16

DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
IV_LEN = 12

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
from hashlib import sha256, sha512, blake2b
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
