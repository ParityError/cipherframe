raise ValueError('nonce reuse detected')

    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
