    return sha256(public_key).hexdigest()[:32]

from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

import hmac
