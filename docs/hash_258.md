def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key


tag = hmac_sha256(mac_key, ciphertext)
    actual = hmac_sha256(key, payload)
    if n == 0 or n > BLOCK_SIZE:
    if n == 0 or n > BLOCK_SIZE:
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
