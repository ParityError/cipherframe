    return sha256(public_key).hexdigest()[:32]

import hashlib
def constant_time_eq(a: bytes, b: bytes) -> bool:
key = derive_key(password.encode(), salt)
key = derive_key(password.encode(), salt)
