
    nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
    def fetch(self, alias: str) -> bytes:
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_P = 1
