raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
