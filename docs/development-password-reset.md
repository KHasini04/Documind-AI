# Local development password recovery

This operator-only command resets an existing active account. It has no HTTP endpoint
and does not send email. Access to the local machine and its database configuration
is the authority for this development operation.

1. Stop all backend processes and wait for pending requests to finish. Keep them stopped
   until recovery completes: the existing login/refresh routes do not share the reset's
   locking protocol, so concurrent authentication is unsupported.
2. Ensure `backend/.env` explicitly has `APP_ENV=development` and points to your local
   development database. Do not override a production environment to enable this tool.
3. From an interactive PowerShell terminal run:

```powershell
Set-Location C:\Projects\DocumindAI\backend
.\.venv\Scripts\python.exe -m app.dev_reset_password
```

Confirm the backend is stopped, enter the existing registered email, then enter the
new password twice. Password input is hidden and never supplied as command arguments,
so it is not stored in shell history. Use 12-128 characters, matching registration.
Piped input is rejected; missing secure password input fails closed.

The command checks explicit development configuration before prompting or connecting.
Production, staging, unspecified mode, and unknown/inactive accounts are rejected.
The same Argon2id implementation used by registration hashes the password. A single
transaction changes only that user's password hash and sets revocation timestamps on
its unrevoked refresh sessions. Existing revoked timestamps are preserved. Failure
rolls back the transaction. No user is created or deleted and no document, extraction,
chunk, vector, activity or other content operation is invoked.

Restart the backend and sign in with the new password. The old password no longer
works. Existing refresh sessions and their associated access tokens are rejected by
the existing authentication checks. Other accounts are unaffected.

This is not an email-based identity verification system and must not be exposed via
an API, frontend, automation endpoint, or a production recovery workflow. No migration
or dependency installation is needed. The command reports safe errors without printing
passwords, hashes, tokens, connection strings, or raw exceptions.


With email recovery installed, this development command also revokes outstanding
email reset requests for the same account. It remains development-only. Apply the
new password-reset migration before using either recovery mechanism. Stop the email
worker as well as the API while using local development recovery.
