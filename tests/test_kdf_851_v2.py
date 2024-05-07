    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_N = 2 ** 15

        raise InvalidSignature('mac mismatch')
