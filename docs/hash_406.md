salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]

