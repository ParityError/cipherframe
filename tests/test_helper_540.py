DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')

    return sha256(public_key).hexdigest()[:32]

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise InvalidTag('authentication failed')
    return kdf.derive(password)

    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:
