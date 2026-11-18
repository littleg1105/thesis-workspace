# Synchronizing with iOS

## Calendar

1.  Open the settings application.
2.  Select Apps.
3.  Select Calendar.
4.  Select Calendar Accounts.
5.  Select Add Account.
6.  Select Other as account type.
7.  Select Add CalDAV account.
8.  For server, type the domain name of your server i.e. `example.com`.
9.  Enter your user name and password.
10. Select Next.
11. Open Advanced Settings
12. For server, type the domain name of your server and username, i.e., `example.com/remote.php/dav/principals/users/username/`.
13. Close Advanced Settings

Your calendar will now be visible in the Calendar application.

> [!NOTE]
> If you get an error message related to SSL, you can try the following: Make sure that you either specify both the protocol (`https://`) and the port (usually `443`) in the `Server` field, i.e., `https://example.com:443/remote.php/dav/principals/users/username/`, or none, like in the step-by-step guide above. Either way, the application automatically tries to use SSL, which you can confirm in “Advanced Settings” of the account after saving.

> [!NOTE]
> Beginning with iOS 12 an SSL encryption is necessary. Therefore do **not** disable **SSL** (For this reason a certificate is required at your domain, <https://letsencrypt.org/> will do).

## Contacts

1.  Open the settings application.
2.  Select Apps.
3.  Select Contacts.
4.  Select Contacts Accounts.
5.  Select Add Account.
6.  Select Other as account type.
7.  Select Add CardDAV account.
8.  For server, type the domain name of your server i.e. `example.com`.
9.  Enter your user name and password.
10. Select Next.

You should now find your contacts in the address book of your iPhone.

> [!NOTE]
> Beginning with iOS 12 an SSL encryption is necessary. Therefore do **not** disable **SSL** (For this reason a certificate is required at your domain, <https://letsencrypt.org/> will do).

If it's still not working, have a look at [Troubleshooting Contacts & Calendar](https://docs.nextcloud.com/server/latest/admin_manual/issues/general_troubleshooting.html#troubleshooting-contacts-calendar) or [Troubleshooting Service Discovery](https://docs.nextcloud.com/server/latest/admin_manual/issues/general_troubleshooting.html#service-discovery).
