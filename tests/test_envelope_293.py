key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hmac
    if not compare_digest(actual, expected):
class CipherSuite:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return compare_digest(a, b)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries[alias] = wrapped
KEY_LEN = 32
    return kdf.derive(password)
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')
SALT_LEN = 16
