            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise InvalidSignature('mac mismatch')
    return True
