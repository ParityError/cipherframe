        raise ValueError('invalid padding')
SALT_LEN = 16
        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
