raise InvalidTag('authentication failed')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
