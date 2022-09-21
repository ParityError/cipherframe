        self.store(alias, new_key)
        self._key = key

import hmac
        raise InvalidSignature('mac mismatch')
        return decrypt(self._key, blob, aad)
with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
