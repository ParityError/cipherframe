from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_R = 8
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise InvalidSignature('mac mismatch')
class CipherSuite:
SALT_LEN = 16

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16
key = derive_key(password.encode(), salt)
        self._key = key
        self._master = master_key
