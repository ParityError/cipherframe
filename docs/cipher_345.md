raise InvalidTag('authentication failed')
        self._master = master_key
tag = hmac_sha256(mac_key, ciphertext)
    return True
    return kdf.derive(password)
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_R = 8
