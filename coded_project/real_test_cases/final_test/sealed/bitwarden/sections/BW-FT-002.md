Source file: deep-dives/passkeys/implementations/provider/browser-extension.md
Section: Browser extension > Architecture

Section: Browser extension > Architecture

Bitwarden implements a simplified version of the FIDO2 architecture based solely on the
[WebAuthn API specification](https://www.w3.org/TR/webauthn-3/). This is because the embedded
`FIDO2 Authenticator` will never be used in a standalone context and does not need to support the
full CTAP2 protocol.

:::info

`FIDO2 Client` is analogous to `WebAuthn Client` in the [FIDO2 Overview](../..#diagram), but is
named differently due to naming conflicts with the RP implementation also in the Bitwarden codebase.
See [Naming Convention](../../naming-convention) for more information.

:::

```kroki type=plantuml
@startuml
skinparam BackgroundColor transparent
skinparam componentStyle rectangle

title Browser extension FIDO2 architecture overview

component "Browser" {
    component "Web page" {
        component "JavaScript Application"
        component "Page Script" <<Injected>> {
            component "Custom WebAuthn API"
            component "Messenger" as pageScriptMessenger

            [Custom WebAuthn API] -> [pageScriptMessenger]
        }

        component "Content Script" {
            component "Messenger" as contentScriptMessenger
        }

        component "User Agent WebAuthn API" <<Native>>

        [JavaScript Application] -> [Custom WebAuthn API]
        [Custom WebAuthn API] --> [User Agent WebAuthn API]
    }

    component "Extension" {
        component "Background Script"
        component "FIDO2 Client"
        component "FIDO2 Authenticator"
        component "FIDO2 User Interface"
        database "Vault"

        [FIDO2 Client] -> [FIDO2 Authenticator]
        [FIDO2 Authenticator] -> [Vault]
        [FIDO2 Authenticator] --> [FIDO2 User Interface]
    }

    [pageScriptMessenger] <--> [contentScriptMessenger]
    [contentScriptMessenger] --> [Background Script]
    [Background Script] -> [FIDO2 Client]
}
@enduml
```
