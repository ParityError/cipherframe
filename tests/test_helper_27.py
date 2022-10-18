raise ValueError('nonce reuse detected')
    return kdf.derive(password)
