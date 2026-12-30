# Proposed CyberShield API v1

Draft for M1–M4 review. No server, worker, model, image module or history integration verified here. The local mock uses no network. The popup's internal scan message is separate from this proposal.

## Candidate pipeline
M4 proposed browser function extractCandidates(imageElement) returns a Promise of an array like this. M1 keeps the element association locally.

```json
[{"url":"https://notice.example/","source":"qr"}]
```

Use qr or ocr for decoded candidates. Return [] for no candidates, reject with image_unreadable or processing_failed on failure. Never open the destination. M1 validates again. DOM sources are text_link, clickable_image, button and banner. Use one source per occurrence. A linked image with an independently decoded QR may yield two candidates.

## POST /api/v1/predict
M1 sends one candidate per JSON request via the worker. The worker uses a fixed configured server origin and validates sender and payload. Never accept arbitrary fetch targets. Proposed privacy baseline sends an absolute HTTP(S) origin with trailing slash only. Strip credentials, query, fragment and paths before sending. Skip private or sensitive hosts unless approved. This loses path features. M2 and M3 must agree on identical training and inference inputs before integration. No page URL, DOM, raw OCR, screenshots or history.

```json
{"request_id":"demo-1","url":"https://notice.example/","source":"text_link"}
```

Validate unique opaque request ID (1–64 ASCII letters, digits or hyphens), source enum and canonical origin (max 2048 characters) on both sides. Reject extra fields and invalid inputs. M3 calls M2 predict(url) locally. Proposed model return value is the prediction object below. M3 validates it and adds request metadata.

```json
{
  "request_id":"demo-1",
  "source":"text_link",
  "prediction":{
    "provider":"ml",
    "model_version":"demo-v1",
    "risk":"high",
    "score":0.91,
    "reasons":["Hostname resembles a known brand"]
  }
}
```

Illustrative 200 response only. Higher finite scores in [0,1] indicate greater phishing concern. M2 owns evaluated thresholds and model version. M1 consumes the label without rounding or recomputing it. low means limited evidence, suspicious means highlight, high means highlight and warn before supported clicks. Neither a low score nor a missing match guarantees safety. Require short plain-text reasons for suspicious and high results. Never echo secret values or render HTML. A test adapter may use provider mock with null score and must be visibly labelled. Never silently substitute mock for unavailable ML.

Bind the ID and source to a live element and its unchanged destination. Drop stale responses. Deduplicate identical in-flight predictions while retaining each element's source. Pending, unknown provider/version, malformed, missing or failed predictions are unverified. Never cache them as low.

## GET /api/v1/history?limit=20
Proposed authenticated M4 dashboard read. No request body. Limit 1–100, newest first, UTC timestamps. Example 200 response for an authorized user.

```json
{"items":[{"id":"demo-2","scanned_at":"2026-12-30T12:00:00Z","origin":"https://notice.example/","source":"qr","prediction":{"provider":"ml","model_version":"demo-v1","risk":"suspicious","score":0.65,"reasons":["Unusual hostname structure"]}}]}
```

M3 must agree on consent, identity, retention and deletion before enabling storage. Disable history without an approved access model. Scope reads to the authenticated owner. Encrypt sensitive records with ChaCha20-Poly1305 and a unique nonce per key per write. Reject tampered records. Exclude mock scans from real history.

## Errors and access
Return JSON for errors, e.g. HTTP 503.

```json
{"request_id":"demo-1","error":{"code":"model_unavailable","message":"Prediction unavailable."}}
```

Omit request_id when unavailable. Use 400 invalid_request, 401 unauthenticated, 403 forbidden, 413 too_large, 429 rate_limited, 500 internal_error or 503 model_unavailable. Avoid stack traces and URL echoes. Display unavailable on network failure, timeout, error or invalid data. No automatic navigation.

Use application/json and HTTPS for deployment. Propose short-lived bearer credentials for private endpoints with server-side authorization. Account flow, prediction access, token issuance, host permissions, allowed origins, rate limits and timeout budget need owner agreement. No credentials bundled in the extension. Restrict CORS independently of authorization. Use synthetic data locally until approved.

Coordinate breaking changes via /api/v2. Review sample fixtures across M1 worker, M2 adapter, M3 routes and M4 dashboard before switching providers. Test valid, malformed, unauthorized, offline, stale and tampered cases.
