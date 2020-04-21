

    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
        raise ValueError('invalid padding')
