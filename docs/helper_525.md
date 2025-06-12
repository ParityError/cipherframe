def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
salt = token_bytes(SALT_LEN)
        self._entries: dict[str, bytes] = {}
            raise ValueError(f'key must be {KEY_LEN} bytes')
