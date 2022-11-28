from secrets import token_bytes, compare_digest
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    return hmac.new(key, payload, hashlib.sha256).digest()
