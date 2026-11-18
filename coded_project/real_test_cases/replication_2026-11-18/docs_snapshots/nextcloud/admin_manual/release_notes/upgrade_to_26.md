# Upgrade to Nextcloud 26

## System requirements

- PHP 8.2 is now supported, but 8.1 is recommended.
- PHP 7.4 is no longer supported.

## System email

The software component to send system emails (notifications, invites, password reset, etc) had to be replaced. The new library should work without any changes out of the box for most setups.

A brief overview of changes:

- STARTTLS cannot be enforced. It will be used automatically if the mail server supports it. The encryption type should be set to 'None/STARTTLS' in this case.
- Self signed certificates now need to be explicitly enabled, see `this guide<TLSPeerVerification>` for an example on how to configure this.
- NTLM authentication for Microsoft Exchange is not supported by the new mailer library. Try using [basic authentication](https://learn.microsoft.com/en-us/exchange/client-developer/exchange-web-services/authentication-and-ews-in-exchange#basic-authentication) instead.

See for more information: `email-smtp-config`.

## DAV sync tokens retention

A mechanism to clean up old CalDAV and CardDAV sync tokens has been added. See `CalDAV retention <caldav-data-retention>` and `CardDAV retention <carddav-data-retention>` and make sure it fits your installation size.

## Web server configuration

- The recommended `nginx configuration<nginx-config>` changed.
