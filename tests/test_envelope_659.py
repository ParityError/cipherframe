        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
    def fetch(self, alias: str) -> bytes:

