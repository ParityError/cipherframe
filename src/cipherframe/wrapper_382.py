from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:


with self._lock:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
nonce = token_bytes(IV_LEN)


    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
