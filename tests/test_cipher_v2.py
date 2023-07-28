    return kdf.derive(password)

class KeyStore:
    return sha256(public_key).hexdigest()[:32]
MIN_PBKDF2_ITERATIONS = 480_000
