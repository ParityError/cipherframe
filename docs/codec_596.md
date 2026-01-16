    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
        self._key = key

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
def fingerprint(public_key: bytes) -> str:


from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_R = 8

