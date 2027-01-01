# Member 3 – Backend and Cryptographic Security

**Session date:** 2027-01-01 (IST)
**Owner:** Member 3
**Branch:** `feature/member-3-backend`

## 1. Role and Responsibilities

Responsible for developing and maintaining the CyberShield Flask backend, including:

- Prediction and scan-history APIs.
- URL validation and request handling.
- Integration with Member 2's ML model.
- SQLite database operations.
- Encryption of sensitive scan records.
- Backend security and integration testing.

## 2. Implementation Status

### Completed

- Flask backend initialized and configured.
- SQLite database created with a `scan_history` table.
- Scan API implemented: `POST /api/scan`.
- Scan history API implemented: `GET /api/history`.
- Scan status update API implemented: `PUT /api/scan/<scan_id>/status`.
- Prediction API implemented: `POST /api/predict`.
- ML model status endpoint implemented: `GET /api/model/status`.
- URL validation implemented for HTTP and HTTPS URLs, hostname, port, whitespace and URL length.
- URL feature extraction module created.
- ML service structure implemented using Joblib and Pandas.
- ChaCha20-Poly1305 encryption implemented for sensitive URL storage.
- Encryption uses a 256-bit key, a randomly generated 12-byte nonce and authenticated encryption.
- Encryption key is loaded from environment configuration (`.env`).
- Parameterized SQLite queries are used for database operations.

### Testing and Verification

- Encryption and decryption round-trip test passed.
- Tampered ciphertext rejection tested.
- Verified that encrypted URLs are stored in SQLite and can be decrypted through the history endpoint.
- Verified persistence of encryption using the configured environment key after restarting Flask.
- Invalid JSON requests return HTTP 400.
- Invalid scan statuses are rejected.
- Prediction endpoint returns an appropriate pending/unavailable response when the ML model is not available.
- Backend requirements and `.gitignore` configured.

## 3. Current Files

Main backend structure:

- `backend/app.py`
- `backend/config.py`
- `backend/database.py`
- `backend/routes/prediction_routes.py`
- `backend/security/encryption.py`
- `backend/services/ml_services.py`
- `backend/services/url_feature_extractor.py`
- `backend/services/url_validator.py`
- `backend/test_encryption.py`
- `backend/requirements.txt`

The encryption key and local database are not intended to be committed to GitHub.

## 4. Current Limitations and Pending Work

- Actual phishing model integration is pending Member 2's trained model and agreed interface.
- Current feature extraction must be aligned with Member 2's preprocessing and training features.
- Current prediction endpoint uses `/api/predict`; the proposed team contract specifies `/api/v1/predict`. This needs agreement before migration.
- Current prediction response is not yet aligned with the proposed structured response containing provider, model version, risk, score and reasons.
- Current scan-history endpoint does not implement authentication or owner-based access control.
- Consent, retention and deletion policies for stored history need team agreement.
- Member 1's extension-to-backend communication has not yet been integrated.
- Member 4's dashboard/history integration is pending.
- Production deployment security, including HTTPS and disabling debug mode, remains pending.

## 5. Security Considerations

- No destination URL is fetched by the backend for classification.
- URL validation is syntactic and does not establish that a destination is safe.
- ChaCha20-Poly1305 provides authenticated encryption for stored URL values.
- Encryption keys must remain outside source control.
- API history access currently lacks authentication and must not be treated as production-ready.
- Prediction failures and unavailable models must never be interpreted as safe results.
- Mock predictions must remain clearly distinguished from actual ML predictions.

## 6. Dependencies and Integration

**Member 1 – Browser Extension**
- Agree on request and response formats.
- Integrate the extension with the Flask prediction API.
- Validate request identifiers and candidate sources.
- Handle pending, failed and stale prediction responses.

**Member 2 – Machine Learning**
- Obtain the trained model artifact.
- Confirm the feature extraction pipeline and feature order.
- Agree on model version, risk thresholds and prediction response format.
- Test inference compatibility with the backend.

**Member 4 – Image Processing and Dashboard**
- Agree on the history response format.
- Coordinate authentication, consent and data-retention requirements.
- Provide authorized access to stored scan history.

## 7. Next Steps

1. Finalize the API contract with all members.
2. Integrate and test Member 2's actual ML model.
3. Connect Member 1's extension to the backend.
4. Implement the agreed history access-control approach.
5. Integrate Member 4's dashboard.
6. Perform end-to-end and security testing.
7. Update project documentation and maintain integration evidence.

## 8. Git Status

- Working branch: `feature/member-3-backend`
- Latest recorded commit: `d8aaa84`
- Branch was synchronized with its remote at the last status check.
- `extension_local_backup/` remains an untracked local backup and must be preserved.

**Overall status:** Backend foundation and initial encryption implementation completed. ML integration, access control, cross-member integration and final security testing remain in progress.