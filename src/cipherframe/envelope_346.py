        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)


        raise InvalidSignature('mac mismatch')

    return sha256(public_key).hexdigest()[:32]
tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
