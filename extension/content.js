
// Keep only redacted destinations for console deduplication in this document.
const detectedLinks = new Set();
const originalTitles = new WeakMap();

function destination(link) {
    if (!(link instanceof HTMLAnchorElement) || !link.hasAttribute("href")) return null;
    const url = URL.parse(link.href);
    return url && ["http:", "https:"].includes(url.protocol) ? url : null;
}

// Development examples only. No match means unverified.
function mockPrediction(url) {
    if (url.username || url.password) {
        return { risk: "high", reason: "The address contains embedded credentials." };
    }
    const labels = url.hostname.split(/[.-]/);
    if (labels.includes("verify") && labels.includes("login")) {
        return { risk: "high", reason: "The hostname combines verify and login." };
    }
    if (labels.includes("verify")) {
        return { risk: "suspicious", reason: "The hostname contains verify." };
    }
    return null;
}

function markLink(link, prediction) {
    // Cloned anchors inherit the warning attributes but not the WeakMap entry.
    const prefix = "CyberShield (mock) · ";
    const hasWarning = link.title.startsWith(prefix);
    if (prediction) {
        if (!hasWarning) originalTitles.set(link, link.getAttribute("title"));
        const title = prefix + prediction.risk + " risk. " + prediction.reason;
        if (link.title !== title) link.title = title;
        if (link.dataset.cybershieldRisk !== prediction.risk) {
            link.dataset.cybershieldRisk = prediction.risk;
        }
    } else if (link.hasAttribute("data-cybershield-risk") || originalTitles.has(link)) {
        if (hasWarning) {
            const title = originalTitles.get(link);
            if (title == null) link.removeAttribute("title");
            else link.title = title;
        }
        originalTitles.delete(link);
        delete link.dataset.cybershieldRisk;
    }
}

const linkSelector = "a[href], a[data-cybershield-risk]";
let lastBase;

function scanNewLinks(links) {
    if (!links || document.baseURI !== lastBase) {
        lastBase = document.baseURI;
        links = document.querySelectorAll(linkSelector);
    }
    const newLinks = [];
    const counts = { total: 0, suspicious: 0, high: 0 };

    links.forEach(link => {
        if (!link.isConnected) return;
        const url = destination(link);
        const prediction = url && mockPrediction(url);
        markLink(link, prediction);
        if (!url) return;

        counts.total++;
        if (prediction) counts[prediction.risk]++;
        const key = url.origin + url.pathname;
        if (!detectedLinks.has(key)) {
            detectedLinks.add(key);
            newLinks.push({
                origin: url.origin,
                type: link.querySelector("img") ? "Clickable Image" : "Text Link"
            });
        }
    });

    if (newLinks.length > 0) {
        console.log(
            "CyberShield: " +
            newLinks.length +
            " new links detected"
        );

        console.table(newLinks);
    }
    return counts;
}

function showWarning(link, url, reason, newTab) {
    const host = document.createElement("div");
    const root = host.attachShadow({ mode: "closed" });
    const style = new CSSStyleSheet();
    style.replaceSync(`
        dialog {
            width: min(25rem, 80vw); padding: 24px; border: 0; border-radius: 14px;
            background: white; color: #0f172a; font: 16px/1.5 system-ui;
            overflow-wrap: anywhere; direction: ltr; text-align: left;
        }
        dialog::backdrop { background: rgb(15 23 42 / 72%); }
        h2 { margin: 0; font-size: 20px; color: #991b1b; }
        button {
            font: inherit; padding: 10px 14px; border-radius: 6px;
            background: white; color: #0f172a; border: 1px solid #64748b; cursor: pointer;
        }
        button:first-of-type { background: #075985; color: white; margin: 4px 12px 4px 0; }
        button:focus-visible { outline: 3px solid #0369a1; outline-offset: 2px; }
        button:disabled { color: #64748b; cursor: default; }
    `);
    root.adoptedStyleSheets = [style];
    const dialog = document.createElement("dialog");
    const heading = document.createElement("h2");
    heading.id = "heading";
    heading.textContent = "CyberShield · High risk (mock)";
    const details = document.createElement("p");
    details.id = "details";
    details.setAttribute("role", "status");
    details.textContent = reason + " You are about to open " + url.origin +
        ". This demo warning uses local rules.";
    dialog.setAttribute("aria-labelledby", heading.id);
    dialog.setAttribute("aria-describedby", details.id);
    const back = document.createElement("button");
    back.textContent = "Go Back";
    back.autofocus = true;
    const proceed = document.createElement("button");
    proceed.textContent = "Proceed Anyway";
    back.onclick = () => dialog.close();
    dialog.onclose = () => {
        host.remove();
        if (link.isConnected) link.focus({ preventScroll: true });
    };
    proceed.onclick = event => {
        if (!event.isTrusted) return;
        if (!link.isConnected || destination(link)?.href !== url.href) {
            details.textContent = "The link changed or disappeared. Go back and check it again.";
            proceed.disabled = true;
            back.focus();
            return;
        }
        dialog.close();
        // Navigate once without replaying page handlers or sending the referring URL.
        const confirmed = document.createElement("a");
        confirmed.href = url.href;
        confirmed.target = newTab ? "_blank" : "_self";
        confirmed.rel = "noopener noreferrer";
        confirmed.click();
    };
    dialog.append(heading, details, back, proceed);
    root.append(dialog);
    document.documentElement.append(host);
    dialog.showModal();
}

function interceptClick(event) {
    if (event.button !== (event.type === "auxclick" ? 1 : 0)) return;
    const link = event.composedPath().find(node => node instanceof HTMLAnchorElement);
    const url = destination(link);
    const prediction = url && mockPrediction(url);
    if (prediction?.risk !== "high") return;

    event.preventDefault();
    event.stopImmediatePropagation();
    if (!event.isTrusted) return;
    const newTab = event.button === 1 || event.ctrlKey || event.metaKey || event.shiftKey ||
        link.target.toLowerCase() === "_blank";
    showWarning(link, url, prediction.reason, newTab);
}

window.addEventListener("click", interceptClick, true);
window.addEventListener("auxclick", interceptClick, true);

// Initial webpage scan
console.log("CyberShield is active");
scanNewLinks();

// Batch only affected links. A base URL change can redirect every relative link.
const pendingLinks = new Set();
let scanTimer;

const observer = new MutationObserver(records => {
    for (const record of records) {
        if (record.type === "attributes" && record.target instanceof HTMLAnchorElement) {
            pendingLinks.add(record.target);
        }
        for (const node of record.addedNodes) {
            if (!(node instanceof Element)) continue;
            if (node.matches(linkSelector)) pendingLinks.add(node);
            node.querySelectorAll(linkSelector).forEach(link => pendingLinks.add(link));
        }
    }
    if (scanTimer || (!pendingLinks.size && document.baseURI === lastBase)) return;
    scanTimer = setTimeout(() => {
        scanTimer = null;
        scanNewLinks(pendingLinks);
        pendingLinks.clear();
    }, 300);
});

// Start observing the webpage
observer.observe(document.documentElement, {
    childList: true,
    subtree: true,
    attributes: true,
    attributeFilter: ["href"]
});

console.log("Continuous monitoring enabled");

// Handle requests from the popup
chrome.runtime.onMessage.addListener(
    (request, sender, sendResponse) => {
        if (request.action === "scan") {
            sendResponse(scanNewLinks());
        }
    }
);

