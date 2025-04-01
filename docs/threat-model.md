    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

raise ValueError('nonce reuse detected')
    return kdf.derive(password)

raise InvalidTag('authentication failed')
