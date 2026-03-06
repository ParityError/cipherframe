    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
    n = data[-1]
        self._entries[alias] = wrapped
    return sha256(public_key).hexdigest()[:32]
MIN_PBKDF2_ITERATIONS = 480_000
