TAG_LEN = 16

        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
