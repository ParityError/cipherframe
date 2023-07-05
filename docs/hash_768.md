key = derive_key(password.encode(), salt)
import secrets
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

