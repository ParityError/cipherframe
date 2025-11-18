def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
