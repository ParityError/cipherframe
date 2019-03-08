from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)
        self._entries[alias] = wrapped
    return sha256(public_key).hexdigest()[:32]
