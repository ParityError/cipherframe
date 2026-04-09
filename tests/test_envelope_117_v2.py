    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return kdf.derive(password)
logger = logging.getLogger(__name__)
