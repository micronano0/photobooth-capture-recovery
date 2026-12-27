/* Photobooth Capture Recovery - Manual dialog */

let started = false;
let dialog = null;
let currentId = null;
let submitting = false;
let translate = null;

const API = "/api/capturerecovery/manual";

const CSS = `
#capture-recovery-manual {
    position: fixed;
    inset: 0;
    z-index: 99999;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(0,0,0,.78);
    padding: 16px;
    box-sizing: border-box;
    font-family: inherit;
}

.crm-panel {
    width: 90vw;
    max-width: 1000px;
    max-height: 95vh;
    overflow: auto;
    padding: clamp(18px,3vw,36px);
    box-sizing: border-box;
    background: #202020;
    color: #fff;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0 12px 48px rgba(0,0,0,.5);
}

.crm-icon {
    color: #ffca28;
    font-size: clamp(40px,7vw,72px);
}

.crm-title {
    font-size: clamp(24px,4vw,44px);
    font-weight: 700;
    margin: 12px 0;
    line-height: 1.2;
}

.crm-message {
    font-size: clamp(18px,3vw,32px);
    margin: 16px 0 28px;
    line-height: 1.3;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}

.crm-actions {
    display: grid;
    grid-template-columns: repeat(3,minmax(0,1fr));
    gap: clamp(8px,2vw,20px);
    margin-top: 24px;
}

.crm-button {
    border: 0;
    border-radius: 14px;
    padding: 18px 6px;
    min-height: 90px;
    color: white;
    font-family: inherit;
    font-size: clamp(14px,2.6vw,30px);
    font-weight: 600;
    cursor: pointer;
    touch-action: manipulation;
}

.crm-button span {
    display: block;
    font-size: clamp(28px,5vw,48px);
    margin-bottom: 8px;
}

.crm-button:disabled {
    opacity: .5;
    cursor: wait;
}

.crm-retry { background: #27843b; }
.crm-skip  { background: #c77700; }
.crm-abort { background: #c62828; }

.crm-error {
    color: #ffca28;
    font-size: 18px;
    margin-top: 16px;
}
`;

function tr(key) {
    return translate(
        "translatedFrontendNotifications.capture_recovery." + key
    );
}

function element(tag, className, text) {
    const node = document.createElement(tag);

    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;

    return node;
}

function closeDialog() {
    if (dialog) dialog.remove();

    dialog = null;
    currentId = null;
}

function showDialog(state) {
    closeDialog();

    currentId = state.request_id;

    dialog = element("div");
    dialog.id = "capture-recovery-manual";
    dialog.setAttribute("role", "dialog");
    dialog.setAttribute("aria-modal", "true");
    dialog.setAttribute("aria-labelledby", "crm-title");

    const panel = element("div", "crm-panel");

    panel.appendChild(element("div", "crm-icon", "⚠"));

    const title = element(
        "div", "crm-title", tr("manual_title")
    );

    title.id = "crm-title";
    panel.appendChild(title);

    const message = state.message == null
        ? tr("manual")
        : state.message;

    if (message !== "") {
        panel.appendChild(
            element("div", "crm-message", message)
        );
    }

    const actions = element("div", "crm-actions");

    const allowed = state.allowed_decisions
        || ["retry", "skip", "abort"];

    actions.style.gridTemplateColumns =
        `repeat(${allowed.length},minmax(0,1fr))`;

    for (const [decision, symbol] of [
        ["retry", "↻"],
        ["skip", "⏭"],
        ["abort", "✕"]
    ]) {
        if (!allowed.includes(decision)) continue;

        const button = element(
            "button",
            "crm-button crm-" + decision
        );

        button.type = "button";

        button.appendChild(element("span", "", symbol));

        button.appendChild(
            document.createTextNode(
                tr("manual_" + decision)
            )
        );

        button.addEventListener("click", () => {
            submit(state.request_id, decision);
        });

        actions.appendChild(button);
    }

    panel.appendChild(actions);
    panel.appendChild(element("div", "crm-error"));

    dialog.appendChild(panel);
    document.body.appendChild(dialog);
}

async function submit(requestId, decision) {
    if (submitting || requestId !== currentId) return;

    submitting = true;

    const buttons = dialog.querySelectorAll("button");
    const error = dialog.querySelector(".crm-error");

    buttons.forEach(button => button.disabled = true);
    error.textContent = "";

    try {
        const response = await fetch(API + "/decision", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                request_id: requestId,
                decision: decision
            }),
            signal: AbortSignal.timeout(5000)
        });

        if (!response.ok && response.status !== 409) {
            throw new Error("HTTP " + response.status);
        }

        closeDialog();

    } catch (err) {
        console.error("[CaptureRecovery]", err);
        error.textContent = tr("manual_error");

    } finally {
        submitting = false;
        buttons.forEach(button => button.disabled = false);
    }
}

async function poll() {
    try {
        if (!submitting) {
            const response = await fetch(API + "/status", {
                cache: "no-store",
                signal: AbortSignal.timeout(5000)
            });

            if (response.ok) {
                const state = await response.json();

                if (!submitting) {
                    if (!state.active) {
                        closeDialog();

                    } else if (state.request_id !== currentId) {
                        showDialog(state);
                    }
                }
            }
        }

    } catch (err) {
        // Keep an existing dialog visible during connection loss.

    } finally {
        setTimeout(poll, 1000);
    }
}

export function startCaptureRecoveryManual(t) {
    translate = t;

    if (started) return;

    started = true;

    const style = element("style");
    style.id = "capture-recovery-manual-style";
    style.textContent = CSS;

    document.head.appendChild(style);

    poll();
}
