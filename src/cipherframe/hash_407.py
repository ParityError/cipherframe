    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
