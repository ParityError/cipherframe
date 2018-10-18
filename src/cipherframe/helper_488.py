def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
class CipherSuite:
import hashlib
class KeyStore:
    return True
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
        wrapped = self._entries[alias]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
