# Passages for story NC-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: _available_events_ocp.md > `OCP\Log\Audit\CriticalActionPerformedEvent`

Section: `OCP\Log\Audit\CriticalActionPerformedEvent`

<div class="versionadded">

22

</div>

Emitted when the admin_audit app should log an entry

## Source 2: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > All other configuration options > filelocking.debug

Section: Configuration Parameters > All other configuration options > filelocking.debug

'filelocking.debug' => false,

Enable debug logging for file locking. This can generate a large volume of log entries, potentially causing performance degradation and large log files on busy instances.

Use with `log.condition` to limit logging in production environments.

Defaults to `false`

## Source 3: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > All other configuration options > query_log_file

Section: Configuration Parameters > All other configuration options > query_log_file

'query_log_file' => '',

Log all database queries to a file.

> [!WARNING]
> This significantly reduces server performance and is intended only for debugging or profiling query interactions. Sensitive data may be logged in plain text.

## Source 4: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > All other configuration options > query_log_file_backtrace

Section: Configuration Parameters > All other configuration options > query_log_file_backtrace

'query_log_file_backtrace' => '',

Include a backtrace in the query log when set to <span class="title-ref">yes</span>.

Requires `query_log_file` to be set.

## Source 5: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > All other configuration options > query_log_file_parameters

Section: Configuration Parameters > All other configuration options > query_log_file_parameters

'query_log_file_parameters' => '',

Include all query parameters in the query log when set to <span class="title-ref">yes</span>.

Requires `query_log_file` to be set.

> [!WARNING]
> This may log sensitive data in plain text.

## Source 6: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > All other configuration options > query_log_file_requestid

Section: Configuration Parameters > All other configuration options > query_log_file_requestid

'query_log_file_requestid' => '',

Prefix all queries with the request ID when set to <span class="title-ref">yes</span>.

Requires `query_log_file` to be set.

## Source 7: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > All other configuration options > redis_log_file

Section: Configuration Parameters > All other configuration options > redis_log_file

'redis_log_file' => '',

Log all Redis requests to a file.

> [!WARNING]
> This significantly reduces server performance and is intended only for debugging or profiling Redis interactions. Sensitive data may be logged in plain text.

## Source 8: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Defaults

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

## Source 9: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Format

Section: Configuration Parameters > Format

The short answer is that `config/` files are plain text files with some special formatting requirements for different types of parameters and values. This makes it extensible and easy for Nextcloud to interact with. It also makes it easy for administrators to view with any text viewer and from the command-line.

Technically these configuration files are PHP files containing a special (to Nextcloud) PHP array called `$CONFIG`. This array consists of various Nextcloud specific "key-value" pairs (in some cases arrays themselves). Each pair has the form `key => value` and is comma-separated.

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

## Source 12: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > log.condition

Section: Configuration Parameters > Logging > log.condition

'log.condition' => [
            'shared_secret' => '57b58edb6637fe3059b3595cf9c41b9',
            'users' => ['sample-user'],
            'apps' => ['files'],
            'matches' => [
                [
                    'shared_secret' => '57b58edb6637fe3059b3595cf9c41b9',
                    'users' => ['sample-user'],
                    'apps' => ['files'],
                    'loglevel' => 1,
                    'message' => 'contains substring'
                ],
            ],
        ],

Log condition for log level increase based on conditions. Once one of these conditions is met, the required log level is set to debug. This allows debugging specific requests, users, or apps

Supported conditions:  
- `shared_secret`: if a request parameter with the name <span class="title-ref">log_secret</span> is set to  
  this value, the condition is met

- `users`: if the current request is done by one of the specified users,  
  this condition is met

- `apps`: if the log message is invoked by one of the specified apps,  
  this condition is met

- `matches`: if all the conditions inside a group match,  
  this condition is met. This allows logging only entries to an app by a few users.

Defaults to an empty array.

## Source 13: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > log_type

Section: Configuration Parameters > Logging > log_type

'log_type' => 'file',

This parameter determines where the Nextcloud logs are sent.

- `file`: the logs are written to file `nextcloud.log` in the default Nextcloud data directory. The log file can be changed with parameter `logfile`.
- `syslog`: the logs are sent to the system log. This requires a syslog daemon to be active.
- `errorlog`: the logs are sent to the PHP `error_log` function.
- `systemd`: the logs are sent to the Systemd journal. This requires a system that runs Systemd and the Systemd journal. The PHP extension `systemd` must be installed and active.

Defaults to `file`

## Source 14: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > log_type_audit

Section: Configuration Parameters > Logging > log_type_audit

'log_type_audit' => 'file',

This parameter determines where the audit logs are sent. See `log_type` for more information.

Defaults to `file`

## Source 15: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > logfile

Section: Configuration Parameters > Logging > logfile

'logfile' => '/var/log/nextcloud.log',

Name of the file to which the Nextcloud logs are written if parameter `log_type` is set to `file`.

Defaults to `[datadirectory]/nextcloud.log`

## Source 16: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > logfile_audit

Section: Configuration Parameters > Logging > logfile_audit

'logfile_audit' => '/var/log/audit.log',

Name of the file to which the audit logs are written if parameter `log_type` is set to `file`.

Defaults to `[datadirectory]/audit.log`

## Source 17: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Logging > syslog_tag_audit

Section: Configuration Parameters > Logging > syslog_tag_audit

'syslog_tag_audit' => 'Nextcloud',

If you maintain different instances and aggregate the logs, you may want to distinguish between them. `syslog_tag_audit` can be set per instance with a unique ID. Only available if `log_type` is set to `syslog` or `systemd`.

The default value is the value of `syslog_tag`.

## Source 18: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Maintenance > ldap_log_file

Section: Configuration Parameters > Maintenance > ldap_log_file

'ldap_log_file' => '',

Log all LDAP requests into a file

Warning: This heavily decreases the performance of the server and is only meant to debug/profile the LDAP interaction manually. Also, it might log sensitive data into a plain text file.

## Source 19: admin_manual/configuration_server/config_sample_php_parameters.md > Configuration Parameters > Modifying

Section: Configuration Parameters > Modifying

Parameters may be modified in a standard text editor (i.e. via the command-line or externally then re-uploaded). They may also, in most cases, be modified using the commands in the `occ config:system:*` namespace.

> [!TIP]
> Incorrectly formatted `key => value` entries (or incorrectly specified values) may not generate immediate errors or problems (such as parsing / syntax errors), but may still lead to unexpected and undesirable results. Review your fully parsed (by PHP) configuration by using the command `occ config:list system` and/or `occ config:list system --private` to identify anything unexpected.

## Source 20: admin_manual/configuration_server/logging_configuration.md > Logging

Section: Logging

Use your Nextcloud log to review system status, or to help debug problems. You may adjust logging levels, and choose how and where log data is stored. If additional event logging is required, you can optionally activate the **admin_audit** app.

When `file` based logging is utilized, both the Nextcloud log and, optionally, the **admin_audit** app log can be viewed within the Nextcloud interface under *Administration settings -\> Logging* (this functionality is provided by the **logreader** app).

Further configuration and usage details for both the standard Nextcloud log and the optional **admin_audit** app log can be found below.

## Source 21: admin_manual/configuration_server/logging_configuration.md > Logging > Admin audit log (Optional)

Section: Logging > Admin audit log (Optional)

By enabling the **admin_audit** app, additional information about various events can be logged. Similar to the normal logging, the audit log can be provided to any of the existing logging mechanisms in `config/config.php`. The default behavior, if no parameters are specified after the app is enabled, is `file` based logging to a file called `audit.log` stored in the `datadirectory`.

If you wish to override this and log to syslog instead the following would be one approach:

    "log_type_audit" => "syslog",
    "syslog_tag_audit" => "Nextcloud",
    "logfile_audit" => "",

## Source 22: admin_manual/configuration_server/logging_configuration.md > Logging > Admin audit log (Optional) > Configuring through admin_audit app settings

Section: Logging > Admin audit log (Optional) > Configuring through admin_audit app settings

Previously the audit logfile was defined in the app config. This config is still used when the system config is not provided, but is considered a legacy parameter.

    occ config:app:set admin_audit logfile --value=/var/log/nextcloud/audit.log

## Source 23: admin_manual/configuration_server/logging_configuration.md > Logging > Admin audit log (Optional) > Integrating into the Web Interface

Section: Logging > Admin audit log (Optional) > Integrating into the Web Interface

The built-in NC `logreader` app (which is what provides the *Administration settings-\>Logging* interface) only accesses the file-based `nextcloud.log`. The **admin_audit** app log output, however, can be integrated into the web interface by configuring it to *also* log to the `nextcloud.log`.

Add the following to your `config.php` (adjusting the path to your own `nextcloud.log` path):

    'log.condition' => [
        'apps' => [ 'admin_audit'],
    ],
    'logfile_audit' => '/var/www/html/data/nextcloud.log',

## Source 24: admin_manual/configuration_server/logging_configuration.md > Logging > Admin audit log (Optional) > Log level interaction

Section: Logging > Admin audit log (Optional) > Log level interaction

If system `loglevel` in `config.php` is set to `2` or higher, audit logging needs to be triggered explicitly by adding the following setting to `config.php`:

    "log.condition" => [
        "apps" => ["admin_audit"],
    ],

Find detailed documentation on auditable events for enterprises in our [customer portal](https://portal.nextcloud.com/article/using-the-audit-log-44.html).

## Source 25: admin_manual/configuration_server/logging_configuration.md > Logging > Log fields explained > Log field breakdown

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

## Source 26: admin_manual/configuration_server/logging_configuration.md > Logging > Log type > errorlog

Section: Logging > Log type > errorlog

All log information will be sent to PHP `error_log()`.

    "log_type" => "errorlog",

> [!WARNING]
> Until version Nextcloud 25 log entries were prefixed with `[owncloud]`. From 26 onwards messages start with `[nextcloud]`.

## Source 27: admin_manual/configuration_server/logging_configuration.md > Logging > Temporary overrides

Section: Logging > Temporary overrides

You can run override the config.php log level of `occ` commands with as `documented here<occ_debugging>`.

## Source 28: admin_manual/configuration_server/logging_configuration.md > Logging > Workflow log

Section: Logging > Workflow log

By default, the workflow log is stored to <span class="title-ref">flow.log</span> in the data folder.

The path of the workflow log can be set as follows:

    occ config:app:set workflowengine logfile --value=/var/log/nextcloud/flow.log

Set the value to <span class="title-ref">/dev/null</span> to avoid storing the log.

## Source 29: automated_tagging.md > Automated tagging of files

Section: Automated tagging of files

Nextcloud's Files Automated Tagging app allows to assign collaborative tags to files and folders based on rules, similar to `access_control`.

## Source 30: automated_tagging.md > Automated tagging of files > Assigning restricted and invisible tags

Section: Automated tagging of files > Assigning restricted and invisible tags

The main functionality of this app is to allow users to indirectly assign restricted and invisible tags to files they upload.

This is especially useful for retention and `access_control`, so people that got the files shared can not remove the tag to stop the retention or allow access against the owners will.

## Source 31: basic.md > Basic APIs > Requesting properties > Supported properties

Section: Basic APIs > Requesting properties > Supported properties

</tr> <tr> <td><p>&lt;oc:permissions /&gt;</p></td> <td><div class="line-block">The permissions that the user has over the<br /> file or folder.

The value is a string<br />
containing letters for all available<br />
permissions.</div></td>
<td><div class="line-block"><code>S</code>: Shared<br />
<code>R</code>: Shareable<br />
<code>M</code>: Mounted<br />
<code>G</code>: Readable<br />
<code>D</code>: Deletable<br />
<code>N</code>: Renameable<br />
<code>V</code>: Moveable<br />
<code>W</code>: Writable (file)<br />
<code>C</code>: Creatable (creating a new file inside the folder)<br />
<code>K</code>: Creatable (creating a new folder inside the folder)</div></td>
</tr>
<tr>
<td><p>&lt;nc:creation_time /&gt;</p></td>
<td><p>Same as <code>creationdate</code>, but as a timestamp.</p></td>
<td><p><code>1675789581</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:mount-type /&gt;</p></td>
<td><p>The type of mount.</p></td>
<td><div class="line-block"><code>''</code> = local<br />
<code>'shared'</code> = received share<br />
<code>'group'</code> = group folder<br />
<code>'external'</code> = external storage<br />
<code>'external-session'</code> = external storage</div></td>
</tr>
<tr>
<td><p>&lt;nc:hide-download /&gt;</p></td>
<td><p>For shares this indicate if any download action should be hidden from the user or not.</p></td>
<td><p><code>true</code> or <code>false</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:is-encrypted /&gt;</p></td>
<td><p>Whether the folder is end-to-end encrypted.</p></td>
<td><div class="line-block"><code>0</code> for <code>false</code><br />
<code>1</code> for <code>true</code></div></td>
</tr>
<tr>
<td><p>&lt;nc:is-mount-root&gt;</p></td>
<td><div class="line-block">This is a special property which is used to<br />
determine if a node is a mount root or not,<br />
e.g.

## Source 32: examples.md > Examples > Read file

Section: Examples > Read file

Get information related to a certain file or folder, information obtained is: `filePath`, `filename`, `isDirectory`, `size` and `date`.

## Source 33: zxcvbn.js:17 > zxcvbn.js:17

### code search hit (pattern: 'audit.*log')
File: core/vendor/zxcvbn/dist/zxcvbn.js:17
```
passwords: "123456,password,12345678,qwerty,123456789,12345,1234,111111,1234567,dragon,123123,baseball,abc123,football,monkey,letmein,shadow,master,696969,mustang,666666,qwertyuiop,123321,1234567890,pussy,superman,654321,1qaz2wsx,7777777,fuckyou,qazwsx,jordan,123qwe,000000,killer,trustno1,hunter,harley,zxcvbnm,asdfgh,buster,batman,soccer,tigger,charlie,sunshine,iloveyou,fuckme,ranger,hockey,computer,starwars,asshole,pepper,klaster,112233,zxcvbn,freedom,princess,maggie,pass,ginger,11111111,131313,fuck,love,cheese,159753,summer,chelsea,dallas,biteme,matrix,yankees,6969,corvette,austin,access,thu
```

## Source 34: zxcvbn.js:18 > zxcvbn.js:18

### code search hit (pattern: 'audit.*log')
File: core/vendor/zxcvbn/dist/zxcvbn.js:18
```
english_wikipedia: "the,of,and,in,was,is,for,as,on,with,by,he,at,from,his,an,were,are,which,doc,https,also,or,has,had,first,one,their,its,after,new,who,they,two,her,she,been,other,when,time,during,there,into,school,more,may,years,over,only,year,most,would,world,city,some,where,between,later,three,state,such,then,national,used,made,known,under,many,university,united,while,part,season,team,these,american,than,film,second,born,south,became,states,war,through,being,including,both,before,north,high,however,people,family,early,history,album,area,them,series,against,until,since,district,county,name,w
```

## Source 35: zxcvbn.js:18 > zxcvbn.js:18

### code search hit (pattern: 'data.*classif')
File: core/vendor/zxcvbn/dist/zxcvbn.js:18
```
english_wikipedia: "the,of,and,in,was,is,for,as,on,with,by,he,at,from,his,an,were,are,which,doc,https,also,or,has,had,first,one,their,its,after,new,who,they,two,her,she,been,other,when,time,during,there,into,school,more,may,years,over,only,year,most,would,world,city,some,where,between,later,three,state,such,then,national,used,made,known,under,many,university,united,while,part,season,team,these,american,than,film,second,born,south,became,states,war,through,being,including,both,before,north,high,however,people,family,early,history,album,area,them,series,against,until,since,district,county,name,w
```

## Source 36: zxcvbn.js:21 > zxcvbn.js:21

### code search hit (pattern: 'audit.*log')
File: core/vendor/zxcvbn/dist/zxcvbn.js:21
```
us_tv_and_film: "you,i,to,that,it,me,what,this,know,i'm,no,have,my,don't,just,not,do,be,your,we,it's,so,but,all,well,oh,about,right,you're,get,here,out,going,like,yeah,if,can,up,want,think,that's,now,go,him,how,got,did,why,see,come,good,really,look,will,okay,back,can't,mean,tell,i'll,hey,he's,could,didn't,yes,something,because,say,take,way,little,make,need,gonna,never,we're,too,she's,i've,sure,our,sorry,what's,let,thing,maybe,down,man,very,there's,should,anything,said,much,any,even,off,please,doing,thank,give,thought,help,talk,god,still,wait,find,nothing,again,things,let's,doesn't,call,told,gr
```
