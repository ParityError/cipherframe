    n = block_size - (len(data) % block_size)

    return sha256(public_key).hexdigest()[:32]
