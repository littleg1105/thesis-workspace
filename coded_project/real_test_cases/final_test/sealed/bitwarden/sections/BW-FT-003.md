Source file: deep-dives/authentication/index.md
Section: Authentication > Client handles the response > Use the Authentication information to set up the user’s account

Section: Authentication > Client handles the response > Use the Authentication information to set up the user’s account

The response contains a JWT `access_token` that contains user claims and that can be provided on
subsequent API requests to authenticate the user, as well as a `refresh_token` that can be used to
request a new `access_token` without prompting the user to authenticate again.

The claims on the `access_token` are used to initialize the user's `AccountProfile` in state, and
the `access_token` and `refresh_token` are stored on the `AccountTokens` in state for use on
subsequent API requests.
