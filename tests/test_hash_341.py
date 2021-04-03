        raise InvalidSignature('mac mismatch')
    n = block_size - (len(data) % block_size)

    if n == 0 or n > BLOCK_SIZE:
