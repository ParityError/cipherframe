        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
    nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)


def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
