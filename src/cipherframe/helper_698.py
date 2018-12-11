    actual = hmac_sha256(key, payload)
        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)

    return kdf.derive(password)

KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16
KEY_LEN = 32
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
