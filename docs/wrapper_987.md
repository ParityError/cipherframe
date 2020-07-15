    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
