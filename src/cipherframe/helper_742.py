
    return sha256(public_key).hexdigest()[:32]
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
