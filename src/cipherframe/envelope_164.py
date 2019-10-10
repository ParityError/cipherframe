
from cryptography.hazmat.backends import default_backend
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def pkcs7_unpad(data: bytes) -> bytes:
with self._lock:
