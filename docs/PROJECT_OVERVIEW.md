# CyberShield – Proactive Multi-Modal Phishing Detection and Pre-Click User Protection System

CyberShield aims to flag possible phishing destinations before users interact with supported pages. The extension identifies links automatically, explains suspicious characteristics and gives users a chance to cancel high-risk navigation. The project addresses phishing only. No prediction establishes website safety.

## Intended user journey
1. Inspect HTTP(S) hyperlinks, linked text and images, banners and buttons with readable destinations. Observe new elements and changed destinations. Keep per-element associations while avoiding repeated predictions.
2. Locally decode QR codes and recognize printed URLs in images. Parse candidates without visiting them. Preserve detection source for explanations.
3. Send minimized URL candidates through the MV3 worker to Flask for lexical, structural and brand analysis. Match each response to the original request and current element.
4. Distinguish suspicious and high risk visually and in text. For supported high-risk activations, offer Go Back and Proceed Anyway. Show live status, counts and threats in the popup. Display unknown on failure.
5. Protect approved history records with authenticated encryption. Let authorized users review risk, reasons and sources on a dashboard.

## Architecture and responsibilities

| Owner | Component | Deliverables |
|---|---|---|
| [M1 Gatha](handovers/MEMBER_1.md) | extension/ | MV3 content script, DOM observation, JS/HTML/CSS popup, warnings, Chrome messaging, Fetch worker, M4 integration, performance and browser tests |
| [M2](handovers/MEMBER_2.md) | ml/ | Labelled data, cleaning, leakage prevention, URL and impersonation features, Python model comparison and metrics, trusted export and explanations |
| [M3](handovers/MEMBER_3.md) | backend/ | Flask validation, inference adapter, secure prediction and history APIs, parameterized SQLite, ChaCha20-Poly1305, keys, optional accounts and tamper tests |
| [M4](handovers/MEMBER_4.md) | image_processing/ and dashboard/ | jsQR, Tesseract.js, browser image APIs, candidate extraction, accuracy and speed tests, history UI, integration testing and module documentation |

The planned flow is DOM and image candidates → content script → worker → Flask → model → Flask → worker → page indicators and popup. Flask separately manages encrypted records → authorized history endpoint → dashboard. No classifier needs to load the destination. Shared tests/ contains controlled regression checks. docs/ contains the [contract proposal](API_CONTRACT.md), [milestones](PROJECT_STATUS.md) and handovers.

## Boundaries
A script may compute a destination only after activation. Cross-origin frames, closed shadow trees, restricted Chrome pages, canvas access and poor image quality constrain extraction. The extension cannot stop someone scanning a QR code with a separate phone. Page-injected UI cannot guarantee enforcement against a hostile page. No automatic browsing or full-page uploads.

The current unpacked extension lives at the workspace root. See [migration](../HANDOVER.md) and status for actual progress. Internal completion is 31 January 2027 and final submission is 7 February 2027.

## Current local demonstration
Load the folder containing manifest.json at chrome://extensions with Developer mode and Load unpacked. For an existing installation click Reload and refresh the test tab. No server or credentials are required.

The top-level HTTP(S) content script examines HTML anchors. It marks each occurrence, including linked images. Hover for a mock reason. Scan Page counts matching elements, including duplicates. The development console shows origins for newly seen origin/path pairs, ignoring credentials, query and fragment. No predictions or records leave the extension. These are demonstration rules only.

| Controlled example | Local result | Activation |
|---|---|---|
| https://demo.test/article | Unverified | Ordinary page behavior |
| https://verify.example/ | Suspicious, dashed red outline | Ordinary page behavior |
| https://verify-login.example/ | High, solid red outline | Modal warning |

The mock splits hostnames at dots and hyphens. An exact verify token flags suspicion. Both verify and login, or embedded URL credentials, trigger high risk. These rules can miss phishing and flag legitimate links. Go Back or Escape cancels. Proceed Anyway rechecks the full destination and requires a fresh click if it changed. The dialog only shows the origin. Confirmation opens the destination without replaying page handlers, using a new tab for explicit _blank, middle or Ctrl/Meta/Shift clicks. A confirmed destination can still receive the original URL parameters.

Only supported clicks after script injection are covered. Context menus, early handlers, script navigation and inaccessible frames can bypass warnings. Named targets, download behavior and custom navigation may differ on confirmation. The popup is manual. Live status, remote inference, encrypted history and image decoding remain future integrations.

Run `python tests/extension_smoke.py` from the workspace root with Python Playwright and its Chromium build installed. The script loads the unpacked extension in a temporary profile and intercepts test-page HTTP(S) requests locally. It exercises the popup document through Chrome messaging, DOM mutations, warning styles, focus, cancellation and explicit navigation. See [M1 test record](handovers/MEMBER_1.md) for coverage.
