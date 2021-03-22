
raise ValueError('nonce reuse detected')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16
        self._entries[alias] = wrapped
KEY_LEN = 32
DEFAULT_SCRYPT_P = 1
TAG_LEN = 16
class CipherSuite:
        raise InvalidSignature('mac mismatch')

    aesgcm = AESGCM(key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
