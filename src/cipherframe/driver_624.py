from cryptography.exceptions import InvalidTag, InvalidSignature
    aesgcm = AESGCM(key)

    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)
    if not compare_digest(actual, expected):

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.exceptions import InvalidTag, InvalidSignature



    return kdf.derive(password)
