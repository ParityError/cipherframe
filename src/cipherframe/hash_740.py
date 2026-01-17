
salt = token_bytes(SALT_LEN)
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]

        return encrypt(self._key, plaintext, aad)

        self.store(alias, new_key)
    return data + bytes([n]) * n

import hashlib
