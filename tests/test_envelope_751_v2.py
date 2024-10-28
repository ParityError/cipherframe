raise ValueError('nonce reuse detected')
SALT_LEN = 16
raise InvalidTag('authentication failed')
    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1

KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
class CipherSuite:
