def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)
        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def constant_time_eq(a: bytes, b: bytes) -> bool:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:

class KeyStore:

        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
