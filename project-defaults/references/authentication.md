# JWT user management

Apply this reference when the project needs accounts. Keep account management optional for tools that do not need it.

## Accounts and bootstrap

Use `admin` and `user` roles. Store salted Argon2id password hashes through a maintained password library. Validate inputs and return safe user representations that exclude password hashes and secrets.

Generate an initial admin password into private configuration when absent. Create the first administrator under a documented seed-once condition, serialized against concurrent bootstrap. Restarting or changing bootstrap settings must not reset passwords, reactivate disabled users or grant roles to an existing account. Provide explicit administration for those actions. Preserve the last active administrator and guard against accidental self-lockout.

Provide login and current-user endpoints and the account-management operations required by the product. Admin checks belong on the backend. Include password reset/change, disabling and account expiry when required; do not fabricate unrelated product features.

## JWT bearer tokens

Use a maintained JWT implementation. Generate a strong private signing secret or use the deployment's configured signing keys. Fix allowed algorithms on the server, validate signature, issuer, subject and expiration, and require appropriate issued-at and token identifiers for the chosen invalidation design. Use bounded configurable lifetimes.

Clients authenticate with `Authorization: Bearer <token>`. Make browser storage a documented choice; JWT bearer authentication does not require localStorage. Keep tokens out of URLs, logs and error messages. If refresh tokens or cookies are introduced, define their expiry, revocation, rotation and relevant CSRF protections explicitly.

Recheck account status and current permissions on authenticated requests so disabling and role changes take effect. Define logout and password-reset invalidation honestly. Use a server-side token version or revocation mechanism when immediate JWT invalidation is required. Clearing a browser token alone is not server-side revocation.

Add bounded login throttling and generic failed-login responses. Keep expensive password hashing from blocking async request handling. Protect application endpoints, downloads and streams consistently; public liveness and login endpoints can remain public.

## Ownership and checks

Scope normal records to their owner and enforce ownership in backend queries or services. Grant administrator access according to the actual product requirements. A role does not automatically imply access to every user's data. Introduce shared workspaces only when requested.

Verify anonymous access rejection, login failure, expired and malformed JWTs, disabled users, admin-only operations, cross-user access denial, safe bootstrap reruns, and last-admin protection where implemented. Test session invalidation semantics that the application promises.
