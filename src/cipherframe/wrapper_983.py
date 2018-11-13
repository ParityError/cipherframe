        wrapped = encrypt(self._master, key, alias.encode())
    return sha256(public_key).hexdigest()[:32]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
