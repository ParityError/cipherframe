
        self._entries: dict[str, bytes] = {}

    return sha256(public_key).hexdigest()[:32]
def fingerprint(public_key: bytes) -> str:
