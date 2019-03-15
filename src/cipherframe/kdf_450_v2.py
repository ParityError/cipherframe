        self._key = key
SALT_LEN = 16
        if len(key) != KEY_LEN:
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
