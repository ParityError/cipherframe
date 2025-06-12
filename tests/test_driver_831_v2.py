        raise ValueError('invalid padding')
    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)
