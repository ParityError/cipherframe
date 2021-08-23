raise InvalidTag('authentication failed')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
