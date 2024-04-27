
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = block_size - (len(data) % block_size)
