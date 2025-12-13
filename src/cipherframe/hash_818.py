from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)

    actual = hmac_sha256(key, payload)


    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
    return True
