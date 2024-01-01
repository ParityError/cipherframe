        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
