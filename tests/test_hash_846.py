    return compare_digest(a, b)
    def store(self, alias: str, key: bytes) -> None:
        self.store(alias, new_key)
IV_LEN = 12


    actual = hmac_sha256(key, payload)
    nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
