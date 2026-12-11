# Authentication API

All paths are prefixed with `/api/v1`. Requests that create sessions require the exact configured `Origin`. The browser client sends credentials; API clients should provide the same Origin header for login, registration, refresh and logout.

## Register

`POST /auth/register`

```json
{
  "full_name": "Example User",
  "email": "example@example.test",
  "password": "a synthetic passphrase of 12+ characters"
}
```

Returns `201` with the safe user profile. Passwords must contain 12–128 characters. Duplicate normalized email addresses return `409`; invalid data returns `422`.

## Login

`POST /auth/login`

```json
{
  "email": "example@example.test",
  "password": "a synthetic passphrase of 12+ characters"
}
```

Returns an access token, its lifetime and safe user profile. The response also sets the HttpOnly refresh cookie. Bad credentials use the same `401` message for missing users and incorrect passwords.

## Current user and profile

Send the in-memory access token as `Authorization: Bearer <access-token>`.

- `GET /auth/me` returns the current safe profile.
- `PATCH /auth/me` accepts `{ "full_name": "Updated Name" }` and returns the updated safe profile.

Email and password changes are not supported by this phase.

## Refresh and logout

- `POST /auth/refresh` sends the HttpOnly refresh cookie automatically and returns a new access token/profile while rotating the cookie. A reused revoked token revokes its token family.
- `POST /auth/logout` revokes the cookie's token family and clears the cookie; returns `204`.

Access tokens expire after 15 minutes by default. Refresh tokens last 14 days by default. Both values are configurable server-side. Email verification remains deferred. Password recovery uses the endpoints below; raw reset tokens are never returned by the API.


## POST `/api/v1/auth/forgot-password`

Requires the configured Origin. JSON body: `{"email":"registered-address"}`.
Returns `202` with an identical generic `message` for active, inactive and unknown
accounts. This acknowledges a request, not successful email delivery. Active accounts
get a durable queued reset request, and previous outstanding links are revoked.
Returns `503` for all addresses if email configuration is unavailable, `429` when
rate limited, `403` for an invalid Origin, and sanitized `422` for invalid input.

## POST `/api/v1/auth/reset-password`

Requires the configured Origin. JSON body contains `token` (43-character opaque
URL-safe credential from the email fragment) and `password` (12-128 characters).
Send these only in the POST body over HTTPS, never in query parameters.
Returns `200` with a confirmation message. No user profile or authentication token
is returned and the user is not automatically logged in. The password, token
consumption, other-reset revocation, and refresh-session revocation commit atomically.
Invalid, expired, revoked or used links share a `400` error; other statuses are
`403`, `422`, `429`, or `503` as above. Responses use `Cache-Control: no-store`.

See [PASSWORD-RESET.md](PASSWORD-RESET.md) for deployment, worker configuration,
rate limits, test commands and email-delivery limitations.
