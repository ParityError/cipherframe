    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    return True
        return decrypt(self._master, wrapped, alias.encode())
from hashlib import sha256, sha512, blake2b
        self._key = key
MAX_NONCE_REUSE = 0

    return True
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise InvalidTag('authentication failed')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
