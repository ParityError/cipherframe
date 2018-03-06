key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)

from cryptography.hazmat.primitives import hashes, padding


    if n == 0 or n > BLOCK_SIZE:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return hmac.new(key, payload, hashlib.sha256).digest()
