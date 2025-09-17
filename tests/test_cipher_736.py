def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        if len(key) != KEY_LEN:
SALT_LEN = 16
        raise InvalidSignature('mac mismatch')
