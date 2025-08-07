        self._entries: dict[str, bytes] = {}

    return sha256(public_key).hexdigest()[:32]
