# System requirements

## Server

For best performance, stability and functionality we have documented some recommendations for running a Nextcloud server.

> [!NOTE]
> If you plan a setup for your organization and you rely on professional deployment consulting (e.g. efficient and reliable scaling) and support, we strongly recommend you to check out our [enterprise support](https://nextcloud.com/enterprise/).

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 79%" />
</colgroup>
<thead>
<tr>
<th><p>Platform</p></th>
<th><p>Options</p></th>
</tr>
</thead>
<tbody>
<tr>
<td><p>Operating System (64-bit)</p></td>
<td><ul>
<li><strong>Ubuntu 24.04 LTS</strong> (recommended)</li>
<li>Ubuntu 22.04 LTS</li>
<li><strong>Red Hat Enterprise Linux 9</strong> (recommended)</li>
<li>Debian 12 (Bookworm)</li>
<li>SUSE Linux Enterprise Server 15</li>
<li>openSUSE Leap 15.6</li>
<li>CentOS Stream</li>
<li>Alpine Linux</li>
</ul></td>
</tr>
<tr>
<td><p>Database</p></td>
<td><ul>
<li>MySQL 8.0 / <strong>8.4</strong> (recommended)</li>
<li>MariaDB 10.6 / 10.11 / <strong>11.4</strong> (recommended) / 11.8</li>
<li>Oracle Database 19c, 21c, 23ai (<em>only as part of an enterprise subscription</em>)</li>
<li>PostgreSQL 14/14/15/16/18</li>
<li>SQLite 3.24+ (<em>only recommended for testing and minimal-instances</em>)</li>
</ul></td>
</tr>
<tr>
<td><p>Webserver</p></td>
<td><ul>
<li><strong>Apache 2.4 with</strong> <code>mod_php</code> <strong>or</strong> <code>php-fpm</code> (recommended)</li>
<li>nginx with <code>php-fpm</code></li>
</ul></td>
</tr>
<tr>
<td><p>PHP Runtime</p></td>
<td><ul>
<li>8.2 (<em>deprecated</em>)</li>
<li>8.3</li>
<li><strong>8.4</strong> (<em>recommended</em>)</li>
<li>8.5</li>
</ul></td>
</tr>
</tbody>
</table>

See `source_installation` for minimum PHP-modules and additional software for installing Nextcloud.

To ensure the full functionality of your Nextcloud, please make sure that the server can reach the `required remote systems<connections_to_remote_servers>`.

### CPU Architecture and OS

A 64-bit CPU, OS and PHP is required for Nextcloud to run well.

32-bit systems are supported, with the following known limitations:

- Dates before Unix Epoch (1970-01-01) are not supported
- Dates after 2038 are not supported

### Memory

Memory requirements for running a Nextcloud server are greatly variable, depending on the numbers of users, apps, files and volume of server activity.

Nextcloud needs a minimum of **128MB** RAM per process, and we recommend a minimum of **512MB** RAM per process.

In low memory environments, some features or apps may require adjustments to their default settings in order to function (or, in some cases, may need to be disabled outright).

> [!WARNING]
> To use the built-in Updater, at least 256MB is required.

### Database requirements for MySQL / MariaDB

The following is currently required if you're running Nextcloud together with a MySQL / MariaDB database:

- InnoDB storage engine (MyISAM is not supported)
- "READ COMMITTED" transaction isolation level (See: `db-transaction-label`)
- Disabled or BINLOG_FORMAT = ROW configured Binary Logging (See: <https://dev.mysql.com/doc/refman/5.7/en/binary-log-formats.html>)
- For **Emoji (UTF8 4-byte) support** see `../configuration_database/mysql_4byte_support`

### Why we drop old PHP versions

Every year, a new PHP version is added and old PHP versions are deprecated. This also affects our documented recommended PHP version.

We try to support old PHP versions for as long as reasonably possible. However the list of security, performance, and bug fixes will only increase, some of those fixes might be considered critical and thus at some point the deprecation will be inevitable.

Thus it is recommended to keep your PHP version up to date.

#### Advantages of upgrading PHP

- **Security**

  PHP deprecates security fixes of old versions. Nextcloud cannot implement security fixes that come with new PHP versions as long as we support deprecated PHP versions, since the syntax that we are allowed to use must be the lowest one of the supported versions, thus the upstream packages of third parties break because they dropped this support.

- **Performance**

  The language continuously improves over time which makes it possible to do more requests in significantly less time.

#### Long term support

If you are running Nextcloud for an organisation-critical use case, you could consider upgrading your subscription to a premium subscription which comes with 5 years of long term support. This means you continue to receive maintenance releases for high and critical security issues, data loss fixes, and regressions within version over this extended period of time.

## Desktop client

We strongly recommend using the latest version of your operating system to get the full and most stable experience out of our clients.

- **Windows** 10+
- **macOS** Monterey (12.0)+ (64-bits only)
  - Please note that your server may need to be Apple App Transport Security compliant in order for the desktop client to connect successfully. This may involve using a digital certificate that is adequately signed to the standards established by Apple. More information is provided by Apple in their developer documentation: <https://developer.apple.com/documentation/security/preventing-insecure-network-connections>
- **Linux** (64-bits only) Should run on any distribution newer than Ubuntu 18.04 with our official AppImage package

## Mobile apps

We strongly recommend using the latest version of your mobile operating system to get the full and most stable experience out of our mobile apps.

### Files App

- **iOS** 17.0+
- **Android** 8.1+

### Talk App

- **iOS** 16.0+
- **Android** 8.0+
- **Nextcloud Server** 19.0+
- **Nextcloud Talk** 9.0+

## Web browser

For the best experience with the Nextcloud web interface, we recommend that you use the latest and supported version of a browser from this list, or one based on those:

- Microsoft **Edge**
- Mozilla **Firefox**
- Google **Chrome**/Chromium
- Apple **Safari**

> [!NOTE]
> If you want to use Nextcloud Talk you should use Mozilla **Firefox** 52+ or Google **Chrome**/Chromium 49+ to have the full experience with video calls and screensharing. Google Chrome/Chromium requires an additional plugin for screensharing.
