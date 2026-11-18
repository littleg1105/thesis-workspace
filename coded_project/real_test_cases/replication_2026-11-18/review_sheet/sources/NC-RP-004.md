# Passages for story NC-RP-004

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: 3072-3072.js:1 > 3072-3072.js:1

### code search hit (pattern: 'unshare')
File: dist/3072-3072.js:1
```
(globalThis.webpackChunknextcloud_ui_legacy=globalThis.webpackChunknextcloud_ui_legacy||[]).push([[3072,9165],{5016(e,t,r){"use strict";r.d(t,{A:()=>o});var i=r(71354),n=r.n(i),s=r(76314),a=r.n(s)()(n());a.push([e.id,".share-expiry-time[data-v-c9199db0]{display:inline-flex;align-items:center;justify-content:center}.share-expiry-time .hint-icon[data-v-c9199db0]{padding:0;margin:0;width:24px;height:24px}.hint-heading[data-v-c9199db0]{text-align:center;font-size:1rem;margin-top:8px;padding-bottom:8px;margin-bottom:0;border-bottom:1px solid var(--color-border)}.hint-body[data-v-c9199db0]{padding:v
```

## Source 2: 3072-3072.js:1 > 3072-3072.js:1

### code search hit (pattern: 'unshare|remove_share|delete_share')
File: dist/3072-3072.js:1
```
(globalThis.webpackChunknextcloud_ui_legacy=globalThis.webpackChunknextcloud_ui_legacy||[]).push([[3072,9165],{5016(e,t,r){"use strict";r.d(t,{A:()=>o});var i=r(71354),n=r.n(i),s=r(76314),a=r.n(s)()(n());a.push([e.id,".share-expiry-time[data-v-c9199db0]{display:inline-flex;align-items:center;justify-content:center}.share-expiry-time .hint-icon[data-v-c9199db0]{padding:0;margin:0;width:24px;height:24px}.hint-heading[data-v-c9199db0]{text-align:center;font-size:1rem;margin-top:8px;padding-bottom:8px;margin-bottom:0;border-bottom:1px solid var(--color-border)}.hint-body[data-v-c9199db0]{padding:v
```

## Source 3: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Activity > activity_use_cached_mountpoints

Section: Configuration Parameters > Activity > activity_use_cached_mountpoints

'activity_use_cached_mountpoints' => false,

Activities in Team Folders and External Storages.

By default, activities in team folders or external storages are only generated for the current user. This is due to a limitations in current implementations. This config flag makes activities in group folders and external storages work like in normal shares (when set to `true`).

> [!WARNING]
> Enabling this comes with some CRITICAL trade-offs:
>
> - If team folder "Advanced Permissions" (ACLs) are used, activities do not respect the permissions and therefore all users see all activities, even for files and directories they do not have access to.
> - Users who had access to a team folder, share, or external storage can see activities in their stream and emails that happen after they are removed until they log in again.
> - Users who are newly added to a team folder, share, or external storage cannot see activities in their stream or emails that happen after they are added until they log in again.

Defaults to `false`

## Source 4: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Default Parameters

Section: Configuration Parameters > Default Parameters

These parameters are configured by the Nextcloud installer, and are required for your Nextcloud server to operate.

## Source 5: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Default Parameters > instanceid

Section: Configuration Parameters > Default Parameters > instanceid

'instanceid' => '',

This is a unique identifier for your Nextcloud installation, created automatically by the installer. This example is for documentation only, and you should never use it because it will not work. A valid `instanceid` is created when you install Nextcloud.

## Source 6: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Default Parameters > serverid

Section: Configuration Parameters > Default Parameters > serverid

'serverid' => -1,

This is a unique identifier for your server.

It is useful when your Nextcloud instance is using different PHP servers. Once it's set it shouldn't be changed.

Value must be an integer, comprised between 0 and 1023.

When config.php is shared between different servers, this value should be overriden with "NC_serverid=\<int\>" on each server. Note that it must be overriden for CLI and for your webserver.

Example for CLI: NC_serverid=42 occ config:list system

## Source 7: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Defaults

Section: Configuration Parameters > Defaults

Nextcloud creates a base `config/config.php` file at installation time containing the most essential parameters for operations. These values are a mixture of auto-generated and drawn from information provided by the administrator at installation time.

The file `config/config.sample.php` lists all the parameters within Nextcloud that can be specified in `config/` files, along with example and default values for each. The content of that sample configuration file is included `below<config-php-sample>` for ease of reference and alongside additional context.

> [!TIP]
> Only add parameters to `config/config.php` that you wish to modify.

<div class="danger">

<div class="title">

Danger

</div>

Do not copy everything from `config/config.sample.php` into your own `config/config.php`! Besides being unnecessary, it will break things and possibly even require re-installation.

</div>

## Source 8: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Format

Section: Configuration Parameters > Format

The short answer is that `config/` files are plain text files with some special formatting requirements for different types of parameters and values. This makes it extensible and easy for Nextcloud to interact with. It also makes it easy for administrators to view with any text viewer and from the command-line.

Technically these configuration files are PHP files containing a special (to Nextcloud) PHP array called `$CONFIG`. This array consists of various Nextcloud specific "key-value" pairs (in some cases arrays themselves). Each pair has the form `key => value` and is comma-separated.

## Source 9: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Format > Types of Values

Section: Configuration Parameters > Format > Types of Values

Strings:

- `"thisIsAnImportantValue"`

- Note: These must be either single or double quoted - i.e. `"string"` or `'string'`.

- Note: IP addresses are considered strings.

- Examples:  
  - `'logo_url' => 'https://example.org',`
  - `'versions_retention_obligation' => 'auto, D',`
  - `'logtimezone' => 'Europe/Berlin',`

Boolean:

- `true` or `false`

- Note: These should **not** be surrounded by quote marks within the configuration file itself.

- Examples:  
  - `'session_keepalive' => true,`
  - `'hide_login_form' => false,`

Numerical:

- `12`

- This includes both integers and floating point numbers.

- Note: These should **not** be surrounded by quote marks within the configuration file itself.

- Examples:  
  - `'loglevel' => 2,`
  - `'session_lifetime' => 60 * 60 * 24,`

Arrays of any of the above types:

- `[ 'value1', 'value2' ]`

- All value types (including other arrays) can be included in arrays.

- Note: Only some parameters support array style values.

- Examples:  
  - `'connectivity_check_domains' => [ 'www.nextcloud.com', 'www.eff.org', ],`
  - `'enabledPreviewProviders' => [ 'OC\Preview\BMP', 'OC\Preview\GIF', 'OC\Preview\JPEG', ],`

> [!TIP]
> Nextcloud attempts to remedy some value type/formatting mistakes, but this is not foolproof. Use the correct formatting (for the type of value in question) to avoid unexpected results arising from values being cast in unexpected ways.

## Source 10: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Introduction

Section: Configuration Parameters > Introduction

Nextcloud uses `config/config.php` as its main configuration file. This file controls various fundamental aspects of server operations. It is typically modified as part of initial deployment, when troubleshooting, and when making adjustments to surrounding infrastructure.

This is a required file for all Nextcloud deployments and thus it is critical for Nextcloud administrators to be familiar with managing it.

This section of the *Administration Manual* documents how to adjust this essential file, certain special characteristics of the `config/` directory, and all of the supported parameters that can be specified in a `config/config.php` file.

> [!NOTE]
> While `config/config.php` is a required file, many Nextcloud or Nextcloud app settings are managed elsewhere and thus not included in it. These settings are typically managed via individual apps.

## Source 11: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Loading

Section: Configuration Parameters > Loading

Configuration files located in `config/` are parsed automatically when Nextcloud starts up. They are also checked for changes periodically (approximately every two seconds in a standard PHP environment running with default *OPcache* settings; approximately every sixty seconds in many pre-packaged Nextcloud installation methods).

The `config/config.php` file may be supplemented by additional `*.config.php` files placed in the `config/` directory (if appropriately named and formatted).

<div class="danger">

<div class="title">

Danger

</div>

Be cautious when naming or creating backup copies of your active `config/config.php`. If a backup is located within `config/` and is named `(ANYTHING).config.php`, it will be loaded as part of your live configuration and override your `config/config.php` values!

</div>

> [!TIP]
> If your configuration changes don't seem to be taking effect, check: (a) your PHP opcache configuration; (b) for additional `*.config.php` files located in `config/`; (c) the documentation for your Nextcloud installation method/package; (d) the output of `occ config:list system`.

## Source 12: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > log_type_audit

Section: Configuration Parameters > Logging > log_type_audit

'log_type_audit' => 'file',

This parameter determines where the audit logs are sent. See `log_type` for more information.

Defaults to `file`

## Source 13: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > logfile_audit

Section: Configuration Parameters > Logging > logfile_audit

'logfile_audit' => '/var/log/audit.log',

Name of the file to which the audit logs are written if parameter `log_type` is set to `file`.

Defaults to `[datadirectory]/audit.log`

## Source 14: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > syslog_tag_audit

Section: Configuration Parameters > Logging > syslog_tag_audit

'syslog_tag_audit' => 'Nextcloud',

If you maintain different instances and aggregate the logs, you may want to distinguish between them. `syslog_tag_audit` can be set per instance with a unique ID. Only available if `log_type` is set to `syslog` or `systemd`.

The default value is the value of `syslog_tag`.

## Source 15: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Modifying

Section: Configuration Parameters > Modifying

Parameters may be modified in a standard text editor (i.e. via the command-line or externally then re-uploaded). They may also, in most cases, be modified using the commands in the `occ config:system:*` namespace.

> [!TIP]
> Incorrectly formatted `key => value` entries (or incorrectly specified values) may not generate immediate errors or problems (such as parsing / syntax errors), but may still lead to unexpected and undesirable results. Review your fully parsed (by PHP) configuration by using the command `occ config:list system` and/or `occ config:list system --private` to identify anything unexpected.

## Source 16: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Sharing > share_folder

Section: Configuration Parameters > Sharing > share_folder

'share_folder' => '/',

Define a default folder for shared files and folders other than root.

Changes to this value will only have effect on new shares.

Defaults to `/`

## Source 17: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Sharing > sharing.enable_mail_link_password_expiration

Section: Configuration Parameters > Sharing > sharing.enable_mail_link_password_expiration

'sharing.enable_mail_link_password_expiration' => false,

Enables expiration for link share passwords sent by email (sharebymail).

The passwords will expire after the configured interval; the users can still request a new one on the public link page.

## Source 18: admin_manual/configuration_server/logging_configuration.md > Logging

Section: Logging

Use your Nextcloud log to review system status, or to help debug problems. You may adjust logging levels, and choose how and where log data is stored. If additional event logging is required, you can optionally activate the **admin_audit** app.

When `file` based logging is utilized, both the Nextcloud log and, optionally, the **admin_audit** app log can be viewed within the Nextcloud interface under *Administration settings -\> Logging* (this functionality is provided by the **logreader** app).

Further configuration and usage details for both the standard Nextcloud log and the optional **admin_audit** app log can be found below.

## Source 19: admin_manual/configuration_server/logging_configuration.md > Logging > Admin audit log (Optional)

Section: Logging > Admin audit log (Optional)

By enabling the **admin_audit** app, additional information about various events can be logged. Similar to the normal logging, the audit log can be provided to any of the existing logging mechanisms in `config/config.php`. The default behavior, if no parameters are specified after the app is enabled, is `file` based logging to a file called `audit.log` stored in the `datadirectory`.

If you wish to override this and log to syslog instead the following would be one approach:

    "log_type_audit" => "syslog",
    "syslog_tag_audit" => "Nextcloud",
    "logfile_audit" => "",

## Source 20: admin_manual/configuration_server/logging_configuration.md > Logging > Admin audit log (Optional) > Configuring through admin_audit app settings

Section: Logging > Admin audit log (Optional) > Configuring through admin_audit app settings

Previously the audit logfile was defined in the app config. This config is still used when the system config is not provided, but is considered a legacy parameter.

    occ config:app:set admin_audit logfile --value=/var/log/nextcloud/audit.log

## Source 21: admin_manual/configuration_server/logging_configuration.md > Logging > Admin audit log (Optional) > Integrating into the Web Interface

Section: Logging > Admin audit log (Optional) > Integrating into the Web Interface

The built-in NC `logreader` app (which is what provides the *Administration settings-\>Logging* interface) only accesses the file-based `nextcloud.log`. The **admin_audit** app log output, however, can be integrated into the web interface by configuring it to *also* log to the `nextcloud.log`.

Add the following to your `config.php` (adjusting the path to your own `nextcloud.log` path):

    'log.condition' => [
        'apps' => [ 'admin_audit'],
    ],
    'logfile_audit' => '/var/www/html/data/nextcloud.log',

## Source 22: admin_manual/configuration_server/logging_configuration.md > Logging > Admin audit log (Optional) > Log level interaction

Section: Logging > Admin audit log (Optional) > Log level interaction

If system `loglevel` in `config.php` is set to `2` or higher, audit logging needs to be triggered explicitly by adding the following setting to `config.php`:

    "log.condition" => [
        "apps" => ["admin_audit"],
    ],

Find detailed documentation on auditable events for enterprises in our [customer portal](https://portal.nextcloud.com/article/using-the-audit-log-44.html).

## Source 23: admin_manual/configuration_server/logging_configuration.md > Logging > Log fields explained > Log field breakdown

Section: Logging > Log fields explained > Log field breakdown

- **reqId** (request id): any log lines related to a single request have the same value
- **level**: logged incident's level, always 1 in audit.log
- **time**: date and time (format and timezone can be configured in config.php)
- **remoteAddr**: the IP address of the user (if applicable – empty for occ commands)
- **user**: acting user's id (if applicable)
- **app**: affected app (always admin_audit in audit.log)
- **method**: HTTP method, for example GET, POST, PROPFIND, etc. – empty on occ calls
- **url**: request path (if applicable – empty on occ calls)
- **message**: event information message
- **userAgent**: user agent (if applicable – empty on occ calls)
- **exception**: Full exception with trace (if applicable)
- **data** additional structured data (if applicable)
- **version**: Nextcloud version at the time of request

Empty value are written as two dashes: `--`.

## Source 24: admin_manual/configuration_server/logging_configuration.md > Logging > Log type > errorlog

Section: Logging > Log type > errorlog

All log information will be sent to PHP `error_log()`.

    "log_type" => "errorlog",

> [!WARNING]
> Until version Nextcloud 25 log entries were prefixed with `[owncloud]`. From 26 onwards messages start with `[nextcloud]`.

## Source 25: admin_manual/configuration_server/logging_configuration.md > Logging > Log type > syslog

Section: Logging > Log type > syslog

All log information will be sent to your default syslog daemon.

    "log_type" => "syslog",
    "syslog_tag" => "Nextcloud",
    "logfile" => "",
    "loglevel" => 3,

## Source 26: admin_manual/configuration_server/logging_configuration.md > Logging > Log type > systemd

Section: Logging > Log type > systemd

All log information will be sent to Systemd journal. Requires [php-systemd](https://github.com/systemd/php-systemd) extension.

    "log_type" => "systemd",
    "syslog_tag" => "Nextcloud",

## Source 27: config.sample.php:1084 > config.sample.php:1084

### code search hit (pattern: 'audit\\.log|audit_log|log_audit')
File: config/config.sample.php:1084
```
* Defaults to ``[datadirectory]/audit.log``
```

## Source 28: config_sample_php_parameters.md > Configuration Parameters > Sharing > sharing.allow_disabled_password_enforcement_groups

Section: Configuration Parameters > Sharing > sharing.allow_disabled_password_enforcement_groups

'sharing.allow_disabled_password_enforcement_groups' => false,

Set to true to enable the feature to add exceptions for share password enforcement

## Source 29: encryption_configuration.md > Server-side encryption configuration > Using user keys > Sharing encrypted files

Section: Server-side encryption configuration > Using user keys > Sharing encrypted files

After encryption is enabled your users must also log out and log back in to generate their personal encryption keys. They will see a yellow warning banner that says "Encryption App is enabled but your keys are not initialized, please log-out and log-in again."

Share owners may need to re-share files after encryption is enabled; users trying to access the share will see a message advising them to ask the share owner to re-share the file with them. For individual shares, un-share and re-share the file. For group shares, share with any individuals who can't access the share. This updates the encryption, and then the share owner can remove the individual shares.

<figure>
<img src="images/encryption9.png" />
</figure>

## Source 30: examples.md > Examples > Delete a share resource > Code example

Section: Examples > Delete a share resource > Code example

``` java
private void startShareRemoval(OCShare share) {
  RemoveRemoteShareOperation operation = new RemoveRemoteShareOperation((int) share.getIdRemoteShared());
  operation.execute(mClient, this, mHandler);
}

@Override
public void onRemoteOperationFinish(RemoteOperation operation, RemoteOperationResult result) {
  if (operation instanceof RemoveRemoteShareOperation) {
    if (result.isSuccess()) {
      // do your stuff here
    }
  }
}
```

## Source 31: files-init.js:1 > files-init.js:1

### code search hit (pattern: 'unshare')
File: dist/files-init.js:1
```
(()=>{var e,s,t,n={4114(e,s,t){"use strict";t.d(s,{u:()=>i});var n=t(10810);function i(){return window._nc_files_pinia||(window._nc_files_pinia=(0,n.Ey)()),window._nc_files_pinia}},4735(e,s,t){"use strict";t.d(s,{L:()=>i,P:()=>a});var n=t(81222);function i(){return 0!==(0,n.C)("files","storageStats",{quota:-1}).quota}function a(){const{default_view:e}=(0,n.C)("files","config",{default_view:"files"});return"personal"!==e||i()?e:"files"}},9165(e,s,t){"use strict";t.d(s,{Brj:()=>g,DvY:()=>l,HzW:()=>w,IyB:()=>n,K5o:()=>i,NZC:()=>o,WBH:()=>f,ZL5:()=>h,bFE:()=>d,fEr:()=>m,hyP:()=>r,jUz:()=>p,kHm:()=
```

## Source 32: files-init.js:1 > files-init.js:1

### code search hit (pattern: 'unshare|remove_share|delete_share')
File: dist/files-init.js:1
```
(()=>{var e,s,t,n={4114(e,s,t){"use strict";t.d(s,{u:()=>i});var n=t(10810);function i(){return window._nc_files_pinia||(window._nc_files_pinia=(0,n.Ey)()),window._nc_files_pinia}},4735(e,s,t){"use strict";t.d(s,{L:()=>i,P:()=>a});var n=t(81222);function i(){return 0!==(0,n.C)("files","storageStats",{quota:-1}).quota}function a(){const{default_view:e}=(0,n.C)("files","config",{default_view:"files"});return"personal"!==e||i()?e:"files"}},9165(e,s,t){"use strict";t.d(s,{Brj:()=>g,DvY:()=>l,HzW:()=>w,IyB:()=>n,K5o:()=>i,NZC:()=>o,WBH:()=>f,ZL5:()=>h,bFE:()=>d,fEr:()=>m,hyP:()=>r,jUz:()=>p,kHm:()=
```

## Source 33: files-main.js:1 > files-main.js:1

### code search hit (pattern: 'unshare')
File: dist/files-main.js:1
```
(()=>{var e,s,n,i={1627(e,t,s){"use strict";s.d(t,{A:()=>r});var n=s(71354),i=s.n(n),a=s(76314),o=s.n(a)()(i());o.push([e.id,".file-list-filters[data-v-8d5155be]{display:flex;flex-direction:column;gap:var(--default-grid-baseline);height:100%;width:100%}.file-list-filters__filter[data-v-8d5155be]{display:flex;align-items:start;justify-content:start;gap:calc(var(--default-grid-baseline, 4px)*2)}.file-list-filters__filter>*[data-v-8d5155be]{flex:0 1 fit-content}.file-list-filters__active[data-v-8d5155be]{display:flex;flex-direction:row;gap:calc(var(--default-grid-baseline, 4px)*2)}","",{version:3
```

## Source 34: files-main.js:1 > files-main.js:1

### code search hit (pattern: 'unshare|remove_share|delete_share')
File: dist/files-main.js:1
```
(()=>{var e,s,n,i={1627(e,t,s){"use strict";s.d(t,{A:()=>r});var n=s(71354),i=s.n(n),a=s(76314),o=s.n(a)()(i());o.push([e.id,".file-list-filters[data-v-8d5155be]{display:flex;flex-direction:column;gap:var(--default-grid-baseline);height:100%;width:100%}.file-list-filters__filter[data-v-8d5155be]{display:flex;align-items:start;justify-content:start;gap:calc(var(--default-grid-baseline, 4px)*2)}.file-list-filters__filter>*[data-v-8d5155be]{flex:0 1 fit-content}.file-list-filters__active[data-v-8d5155be]{display:flex;flex-direction:row;gap:calc(var(--default-grid-baseline, 4px)*2)}","",{version:3
```

## Source 35: occ_command.md > Using the occ command > Files Sharing

Section: Using the occ command > Files Sharing

Commands for handling shares:

    sharing
     sharing:cleanup-remote-storages  Cleanup shared storage entries that have no matching entry in the shares_external table
     sharing:expiration-notification  Notify share initiators when a share will expire the next day
     sharing:delete-orphan-shares     Delete shares where the owner no longer has access to the file or the file is not available anymore

## Source 36: ocs-share-api.md > OCS Share API > Local Shares > Share attributes

Section: OCS Share API > Local Shares > Share attributes

Share attributes are used for more advanced flags like permissions.

``` json
[
    { "scope": "permissions", "key": "download", "value": false }
]
```

> [!WARNING]
> Since Nextcloud 30, the `enabled` key have bee renamed to `value` and supports more than boolean.

#### Download permission

To remove the download permission from a share, use the following serialized string in the "attributes" parameter:

``` json
[
    { "scope": "permissions", "key": "download", "value": false }
]
```

This will prevent users from downloading the files from the share. For specific file types like office files, it will still be possible to view the files using the appropriate viewer app, which itself will present the file in a way that downloading will not be allowed.

By default when unset, the "download" attribute will be true and so the download permission will be granted.

#### File request

When creating a link or mail share, you can enable the file request feature. It will ask recipients to enter their name and all uploaded files will be stored in a separate folder with the provided name.

``` json
[
    { "scope": "fileRequest", "key": "enabled", "value": true }
]
```

When creating the file request, you can also provide an array of emails. Traditionally, only one is allowed with the <span class="title-ref">shareWith</span> parameter, but you can provide a list of emails via attributes. This only works for MAIL shares.

``` json
[
    { "scope": "fileRequest", "key": "enabled", "value": true },
    { "scope": "shareWith", "key": "emails", "value": ["maria@company.com", "paul@company.com"] }
]
```

> [!NOTE]
> You will have to provide an empty string as <span class="title-ref">shareWith</span> parameter when creating the share. Updating or creating the share with those parameters, will NOT send an email to the recipients. You will have to use the <span class="title-ref">send-email</span> endpoint to send the email.
