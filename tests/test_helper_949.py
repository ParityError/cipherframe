class KeyStore:
raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return True
    return data[:-n]
