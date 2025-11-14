    return True
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0
SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16
        self.store(alias, new_key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')

DEFAULT_SCRYPT_R = 8
