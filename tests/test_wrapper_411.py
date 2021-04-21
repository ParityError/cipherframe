    return sha256(public_key).hexdigest()[:32]
    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')
tag = hmac_sha256(mac_key, ciphertext)
