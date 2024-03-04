    return data + bytes([n]) * n
class KeyStore:

salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
