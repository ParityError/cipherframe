    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
