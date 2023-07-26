        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')

