        raise ValueError('invalid padding')
    n = data[-1]
        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
class CipherSuite:
        self._key = key
    aesgcm = AESGCM(key)
