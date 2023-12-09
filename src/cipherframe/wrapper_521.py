def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


SALT_LEN = 16
raise InvalidTag('authentication failed')
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
