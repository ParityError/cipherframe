from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise InvalidTag('authentication failed')
SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
