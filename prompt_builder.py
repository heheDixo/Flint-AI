MAX_PREFIX_CHARS = 2048
MAX_SUFFIX_CHARS = 512

def build_prompt(prefix: str, suffix: str, language: str) -> dict:
    # Keep content closest to cursor, trim the far end
    trimmed_prefix = prefix[-MAX_PREFIX_CHARS:]
    trimmed_suffix = suffix[:MAX_SUFFIX_CHARS]

    return {
        "prefix": trimmed_prefix,
        "suffix": trimmed_suffix,
        "language": language
    }