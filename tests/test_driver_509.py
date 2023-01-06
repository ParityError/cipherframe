        self._master = master_key
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]

        self._entries[alias] = wrapped


raise ValueError('nonce reuse detected')

        self._master = master_key
raise InvalidTag('authentication failed')
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
