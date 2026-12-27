/* Photobooth Capture Recovery - Localization */

const german = {
    "Single Image": "Einzelbild",
    "Single image": "Einzelbild",
    "Single Image Recovery": "Einzelbild-Wiederherstellung",
    "SingleImageRecoverySettings": "Einzelbild-Wiederherstellung",
    "Enable single image recovery": "Wiederherstellung für Einzelbilder aktivieren",
    "Enable recovery of failed single image captures.": "Fehlgeschlagene Einzelbildaufnahmen wiederherstellen.",
    "Enable recovery of failed image and collage captures.": "Wiederherstellung fehlgeschlagener Einzelbild- und Collagenaufnahmen aktivieren.",
    "Collage retries": "Collagen-Wiederholungsversuche",
    "Collage fallback": "Collagen-Ersatzstrategie",
    "Action after all automatic retries have failed: manual = wait for user input; abort = abort image capture.": "Vorgehensweise nach fehlgeschlagenen Einzelbild-Aufnahmeversuchen.",
    "Use null for the automatic language default. Leave empty to disable this message.": "Automatischen Standardtext verwenden oder einen eigenen Text eingeben. Ein leerer Text deaktiviert die Meldung.",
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
    "Enable Capture Recovery": "Aufnahme-Wiederherstellung aktivieren",
    "Enable recovery of failed collage captures.": "Fehlgeschlagene Fotoaufnahmen innerhalb einer Collage wiederherstellen.",
    "Automatic retries": "Automatische Wiederholungsversuche",
    "Number of additional capture attempts per photo.": "Anzahl zusätzlicher Aufnahmeversuche pro Foto.",
    "Retry delay": "Wartezeit vor Wiederholung",
    "Waiting time in seconds before retrying.": "Wartezeit in Sekunden vor einem erneuten Aufnahmeversuch.",
    "Show the countdown again before retrying.": "Vor einem erneuten Aufnahmeversuch den Countdown anzeigen.",
    "Show notification": "Benachrichtigungen anzeigen",
    "Notify the user when a capture fails.": "Bei fehlgeschlagenen Aufnahmen Benachrichtigungen anzeigen.",
    "Fallback mode": "Ersatzstrategie",
    "Action after all automatic retries have failed: replacement = use selected image; previous = reuse previous successful photo; empty = leave slot empty; manual = wait for user input; abort = abort collage.": "Vorgehensweise, wenn alle automatischen Aufnahmeversuche fehlgeschlagen sind.",
    "Replacement image": "Ersatzbild",
    "Image used in replacement mode.": "Bild, das anstelle einer fehlgeschlagenen Aufnahme verwendet wird.",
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
    "Leave empty to disable this message.": "Leer lassen, um diese Meldung zu deaktivieren.",
    "Collage": "Collage",
    "Collage Recovery": "Collagen-Wiederherstellung",
    "CollageRecoverySettings": "Collagen-Wiederherstellung",
    "Enable collage recovery": "Wiederherstellung für Collagen aktivieren",
    "single_image": "Einzelbild",
    "collage": "Collage"
};

export function recoveryIsGerman(locale) {
    return String(locale || "")
        .toLowerCase()
        .split(/[-_]/)[0] === "de";
}

export function recoveryTranslate(text, locale) {
    if (!recoveryIsGerman(locale)) {
        return text;
    }

    return Object.prototype.hasOwnProperty.call(german, text)
        ? german[text]
        : text;
}

export function recoveryLocalizeSchema(schema, locale) {
    const result = JSON.parse(JSON.stringify(schema));

    function walk(node) {
        if (!node || typeof node !== "object") {
            return;
        }

        for (const key of ["title", "description"]) {
            if (typeof node[key] === "string") {
                const original = node[key];
                node[key] = recoveryTranslate(original, locale);

                if (key === "title") {
                    const labels = {
                        "Retry message": "... on retry",
                        "Previous photo message": "... when using the previous photo",
                        "Replacement image message": "... when using a replacement image",
                        "Empty slot message": "... when leaving a photo slot empty",
                        "Camera recovery message": "... during camera recovery",
                        "Manual retry message": "... on manual retry",
                        "Abort message": "... on abort"
                    };

                    if (Object.hasOwn(labels, original)) {
                        node[key] = recoveryIsGerman(locale)
                            ? node[key].replace(/^Meldung /, "... ")
                            : labels[original];
                    }

                    if (["Notifications", "NotificationSettings"].includes(original)) {
                        node[key] += " ...";
                    }
                }
            }
        }

        for (const value of Object.values(node)) {
            walk(value);
        }
    }

    walk(result);
    return result;
}

export function recoveryFormsI18n(locale) {
    return {
        locale: locale || "en",
        translate: (key, fallback) => {
            const normalized = String(fallback || "")
                .toLowerCase()
                .replace(/[_-]/g, " ")
                .trim();

            if (normalized === "single image") {
                return recoveryIsGerman(locale)
                    ? "Einzelbild"
                    : "Single Image";
            }

            if (normalized === "collage") {
                return "Collage";
            }

            return recoveryTranslate(fallback, locale);
        }
    };
}

/* BEGIN RECOVERY NOTIFICATION CONTROLS */
const recoveryDefaultMessages = {
    "en": {
        "retry": "Capture failed. Trying again...",
        "previous": "Using the previous photo.",
        "replacement": "Using a replacement image.",
        "empty": "This photo slot will remain empty.",
        "recovery": "Preparing camera. Please wait...",
        "manual": "Please retry the capture.",
        "abort": "Photo session aborted."
    },
    "de": {
        "retry": "Aufnahme fehlgeschlagen. Neuer Versuch...",
        "previous": "Das vorherige Foto wird verwendet.",
        "replacement": "Ein Ersatzbild wird verwendet.",
        "empty": "Dieses Fotofeld bleibt leer.",
        "recovery": "Kamera wird vorbereitet. Bitte warten...",
        "manual": "Bitte die Aufnahme wiederholen.",
        "abort": "Die Fotosession wurde abgebrochen."
    }
};

export function recoveryIsConfigPage() {
    return location.hash.split("?")[0] ===
        "#/admin/config/photoboothcapturerecovery.photoboothcapturerecovery";
}

export function recoveryIsNotification(path) {
    return recoveryIsConfigPage() && [
        "notifications.retry",
        "notifications.previous",
        "notifications.replacement",
        "notifications.empty",
        "notifications.recovery",
        "notifications.manual",
        "notifications.abort"
    ].includes(String(path));
}

export function recoveryIsFallbackMode(path) {
    return recoveryIsConfigPage() &&
        ["collage.fallback_mode", "single_image.fallback_mode"]
            .includes(String(path));
}

export function recoveryDefaultMessage(path, locale) {
    const key = String(path).split(".").pop();
    const language = recoveryIsGerman(locale) ? "de" : "en";

    return recoveryDefaultMessages[language][key] || "";
}

export function recoveryNotificationValue(path, value, locale) {
    return value == null
        ? recoveryDefaultMessage(path, locale)
        : value;
}

export function recoveryNotificationStatus(value, locale) {
    const de = recoveryIsGerman(locale);

    if (value == null) {
        return de ? "Automatischer Standardtext" : "Automatic default text";
    }

    if (value === "") {
        return de ? "Meldung deaktiviert" : "Notification disabled";
    }

    return de ? "Individueller Text" : "Custom text";
}

export function recoveryResetLabel(locale) {
    return recoveryIsGerman(locale)
        ? "Standardtext wiederherstellen"
        : "Restore default text";
}

export function recoveryNotificationHelp(locale) {
    return recoveryIsGerman(locale)
        ? "Texte können individuell angepasst werden. Ein leeres Textfeld deaktiviert die Meldung. Mit dem Zurücksetzen-Symbol wird der automatische Standardtext wiederhergestellt."
        : "Messages can be customized. An empty field disables the notification. Use the reset icon to restore the automatic default text.";
}

/* END RECOVERY NOTIFICATION CONTROLS */
