# CyberShield – Proactive Multi-Modal Phishing Detection and Pre-Click User Protection System

## Permanent session instructions
Every agent must read this file before edits, then [HANDOVER](HANDOVER.md), the assigned member's record, [status](docs/PROJECT_STATUS.md), [overview](docs/PROJECT_OVERVIEW.md) and [contract](docs/API_CONTRACT.md). Check branch, working tree, recent commits and relevant peer handovers. Inspect actual files and all callers before changing behavior. Verify that the checkout and latest available shared documentation match the task. In the standalone folder record Git as unavailable and preserve the unpacked path.

## Objective and architecture
Help users notice potential phishing before interacting with supported webpages. Extract accessible destinations without following them, explain risk and allow informed choices. Coverage is partial. This project cannot certify safety or detect general malware. Internal completion 31 January 2027. Final submission 7 February 2027.

Target data flow and directory ownership
- M1 Gatha owns extension/ (five files at the root of the standalone copy). JavaScript, HTML, CSS, Chrome MV3. Inspect DOM anchors, image links, accessible buttons and banners. Observe insertions and destination changes, deduplicate work, integrate M4 candidates, show indicators, accessible Go Back / Proceed Anyway warnings and live popup counts. Test supported pages, permission use, speed and offline states.
- M4 owns image_processing/ and dashboard/. Browser image APIs, jsQR and Tesseract.js extract QR and OCR URL candidates locally. Document interfaces, measure accuracy and performance, coordinate integration tests. HTML/CSS/JS dashboard reads authorized scan history with sources, reasons and risk.
- M1 sends minimized candidates via Chrome messaging to a background service worker using Fetch. M3 owns backend/ with Python Flask prediction and history endpoints, validation, authorization, model integration, SQLite parameterized queries, authenticated encryption and security tests.
- M2 owns ml/. Clean and deduplicate labelled datasets, prevent split leakage, derive URL and brand features, compare Random Forest and Logistic Regression with Pandas, NumPy and Scikit-learn. Report accuracy, precision, recall, F1 and confusion matrices. Export trusted Joblib model and stable prediction interface with scores and reasons.
- M3 returns M2 results via worker to M1. Bind only to the current destination. M3 encrypts permitted records for M4 history. This is the target design. Check status before assuming availability. Use clearly labelled mock results during development.
- tests/ and docs/ are shared. Each member primarily edits their own handover. Coordinate shared interfaces and other owners' files first.

## Standards and safety
- Preserve working behavior and user edits. Make the smallest readable incremental change. Follow local conventions, use built-ins first, avoid extra permissions, dependencies and unrelated rewrites.
- Never visit a candidate to classify it. Treat DOM, messages, model output, QR and OCR as untrusted. Parse and validate schemes, lengths and fields at boundaries. Render text with textContent. Keep extension privileges separate from page data.
- Prefer local processing. Minimize logs, requests and retention. Avoid URL credentials, tokens, sensitive parameters, page content and browsing history. Keep secrets out of source, tests and docs. Require protected transport and access controls for deployment.
- M3 uses ChaCha20-Poly1305 with a fresh unique nonce per key and encryption, authenticated reads and managed keys outside source. Test tampering. Use Argon2id if accounts exist. Never deserialize untrusted model files.
- Failures, pending work and invalid results remain unknown. Never label them safe. Document unsupported script destinations, frames, external QR scans and interception limits.
- Verify each phase before progressing. Add a focused regression check for new logic. Use controlled pages and reserved domains only. Exercise duplicates, dynamic changes, errors, keyboard/focus, cancellation, privacy and performance where relevant. Record commands, environment, actual pass/fail and untested cases.

## Collaboration and handover
The shared GitHub repository is https://github.com/rosebejoy456/cybershield. It is public. Verify origin and review every staged file for sensitive data before publication.
Use the branch and sync workflow in HANDOVER.md. Never discard local changes, overwrite another member's work, force-push or merge unrelated changes. Obtain authorization before push or merge. Keep commits small and descriptive with code, tests and handover together.
Immediately after meaningful edits, fixes, decisions and important tests, update the owner's handover with date, changed files, commands, evidence, incomplete work, limitations, impact on peers and next step. For Gatha always update [Member 1](docs/handovers/MEMBER_1.md). Update affected architecture, status and contract docs alongside changes. Before finishing review Git status and diffs including staged and untracked files, reconcile documentation against code and leave a fresh agent able to resume without chat.

<!-- postman-cli:installation:start -->
Postman CLI is installed on this device, and can be used for API Engineering work.
<!-- postman-cli:installation:end -->
