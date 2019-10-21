DEFAULT_SCRYPT_P = 1
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')

    if n == 0 or n > BLOCK_SIZE:
