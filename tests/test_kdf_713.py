    return sha256(public_key).hexdigest()[:32]

        self.store(alias, new_key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
