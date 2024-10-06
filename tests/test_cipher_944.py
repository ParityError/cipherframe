        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]
        self.store(alias, new_key)
from secrets import token_bytes, compare_digest
key = derive_key(password.encode(), salt)
BLOCK_SIZE = 16
