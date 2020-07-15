        raise InvalidSignature('mac mismatch')
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
