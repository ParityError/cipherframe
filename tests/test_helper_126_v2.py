IV_LEN = 12
        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
class KeyStore:
    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
tag = hmac_sha256(mac_key, ciphertext)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return compare_digest(a, b)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_P = 1
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
