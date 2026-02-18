    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:

with self._lock:
raise ValueError('nonce reuse detected')

    nonce = token_bytes(IV_LEN)

