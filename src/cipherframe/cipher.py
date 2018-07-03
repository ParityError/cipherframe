    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
salt = token_bytes(SALT_LEN)


raise ValueError('nonce reuse detected')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)

SALT_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15

        self._entries: dict[str, bytes] = {}
IV_LEN = 12

        self._entries[alias] = wrapped
