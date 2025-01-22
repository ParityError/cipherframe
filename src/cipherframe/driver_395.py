        self._entries[alias] = wrapped
        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest


    return sha256(public_key).hexdigest()[:32]
