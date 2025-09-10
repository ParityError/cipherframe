
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
