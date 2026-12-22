from app.schemas.chat import Intent


CLINICAL_KEYWORDS = {
    "pregnant",
    "pregnancy",
    "malaria",
    "fever",
    "headache",
    "bleeding",
    "child",
    "baby",
    "symptoms",
    "treatment",
    "health",
}

OPERATIONAL_KEYWORDS = {
    "inventory",
    "stock",
    "stockout",
    "facility",
    "facilities",
    "supplies",
    "consumption",
    "district",
    "resupply",
}


def classify_intent(message: str) -> Intent:

    text = message.lower()

    clinical_matches = sum(
        word in text for word in CLINICAL_KEYWORDS
    )

    operational_matches = sum(
        word in text for word in OPERATIONAL_KEYWORDS
    )

    if clinical_matches > operational_matches:
        return Intent.CLINICAL

    if operational_matches > clinical_matches:
        return Intent.OPERATIONAL

    return Intent.UNKNOWN