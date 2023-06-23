import secrets
    actual = hmac_sha256(key, payload)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]

    return AESGCM(key).decrypt(nonce, ct, aad)
