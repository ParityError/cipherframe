raise InvalidTag('authentication failed')

    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
        self._entries: dict[str, bytes] = {}
