"""German translations for Photobooth Capture Recovery."""

GERMAN = {
    "Single Image": "Einzelbild",
    "Single image": "Einzelbild",
    'Single Image Recovery': 'Einzelbild-Wiederherstellung',
    'SingleImageRecoverySettings': 'Einzelbild-Wiederherstellung',
    'Enable single image recovery': 'Wiederherstellung für Einzelbilder aktivieren',
    'Enable recovery of failed single image captures.': 'Fehlgeschlagene Einzelbildaufnahmen wiederherstellen.',
    'Enable recovery of failed image and collage captures.': 'Wiederherstellung fehlgeschlagener Einzelbild- und Collagenaufnahmen aktivieren.',
    'Collage retries': 'Collagen-Wiederholungsversuche',
    'Collage fallback': 'Collagen-Ersatzstrategie',
    'Action after all automatic retries have failed: manual = wait for user input; abort = abort image capture.': 'Vorgehensweise nach fehlgeschlagenen Einzelbild-Aufnahmeversuchen.',
    "Use null for the automatic language default. Leave empty to disable this message.":
        "Automatischen Standardtext verwenden oder einen eigenen Text eingeben. Ein leerer Text deaktiviert die Meldung.",

    "Photobooth Capture Recovery": "Aufnahme-Wiederherstellung",

    "Common": "Allgemein",
    "Retry": "Collagen-Wiederholungsversuche",
    "RetrySettings": "Collagen-Wiederholungsversuche",
    "Retry Settings": "Collagen-Wiederholungsversuche",
    "Fallback": "Collagen-Ersatzstrategie",
    "FallbackSettings": "Collagen-Ersatzstrategie",
    "Fallback Settings": "Collagen-Ersatzstrategie",
    "Notifications": "Benachrichtigungen",
    "NotificationSettings": "Benachrichtigungen",
    "Notification Settings": "Benachrichtigungen",

    "Enable Capture Recovery":
        "Aufnahme-Wiederherstellung aktivieren",

    "Enable recovery of failed collage captures.":
        "Fehlgeschlagene Fotoaufnahmen innerhalb einer Collage wiederherstellen.",

    "Automatic retries":
        "Automatische Wiederholungsversuche",

    "Number of additional capture attempts per photo.":
        "Anzahl zusätzlicher Aufnahmeversuche pro Foto.",

    "Retry delay":
        "Wartezeit vor Wiederholung",

    "Waiting time in seconds before retrying.":
        "Wartezeit in Sekunden vor einem erneuten Aufnahmeversuch.",


    "Show the countdown again before retrying.":
        "Vor einem erneuten Aufnahmeversuch den Countdown anzeigen.",

    "Show notification":
        "Benachrichtigungen anzeigen",

    "Notify the user when a capture fails.":
        "Bei fehlgeschlagenen Aufnahmen Benachrichtigungen anzeigen.",

    "Fallback mode":
        "Ersatzstrategie",

    (
        "Action after all automatic retries have failed: "
        "replacement = use selected image; "
        "previous = reuse previous successful photo; "
        "empty = leave slot empty; "
        "manual = wait for user input; "
        "abort = abort collage."
    ):
        "Vorgehensweise, wenn alle automatischen "
        "Aufnahmeversuche fehlgeschlagen sind.",

    "Replacement image":
        "Ersatzbild",

    "Image used in replacement mode.":
        "Bild, das anstelle einer fehlgeschlagenen Aufnahme verwendet wird.",

    "replacement": "Ersatzbild verwenden",
    "previous": "Vorheriges Foto verwenden",
    "empty": "Fotofeld leer lassen",
    "manual": "Aufnahme manuell wiederholen",
    "abort": "Fotosession abbrechen",

    "Retry message": "Meldung bei Wiederholung",
    "Previous photo message": "Meldung bei vorherigem Foto",
    "Replacement image message": "Meldung bei Ersatzbild",
    "Empty slot message": "Meldung bei leerem Fotofeld",
    "Camera recovery message": "Meldung bei Kamera-Wiederherstellung",
    "Manual retry message": "Meldung bei manueller Wiederholung",
    "Abort message": "Meldung bei Abbruch",

    "Leave empty to disable this message.":
        "Leer lassen, um diese Meldung zu deaktivieren.",
    'Collage': 'Collage',
    'Collage Recovery': 'Collagen-Wiederherstellung',
    'CollageRecoverySettings': 'Collagen-Wiederherstellung',
    'Enable collage recovery': 'Wiederherstellung für Collagen aktivieren',
    'single_image': 'Einzelbild',
    'collage': 'Collage',
}


DEFAULT_MESSAGES = {
    "en": {
        "retry": "Capture failed. Trying again...",
        "previous": "Using the previous photo.",
        "replacement": "Using a replacement image.",
        "empty": "This photo slot will remain empty.",
        "recovery": "Preparing camera. Please wait...",
        "manual": "Please retry the capture.",
        "abort": "Photo session aborted.",
    },
    "de": {
        "retry": "Aufnahme fehlgeschlagen. Neuer Versuch...",
        "previous": "Das vorherige Foto wird verwendet.",
        "replacement": "Ein Ersatzbild wird verwendet.",
        "empty": "Dieses Fotofeld bleibt leer.",
        "recovery": "Kamera wird vorbereitet. Bitte warten...",
        "manual": "Bitte die Aufnahme wiederholen.",
        "abort": "Die Fotosession wurde abgebrochen.",
    },
}
