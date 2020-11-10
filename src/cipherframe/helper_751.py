    return True
        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
