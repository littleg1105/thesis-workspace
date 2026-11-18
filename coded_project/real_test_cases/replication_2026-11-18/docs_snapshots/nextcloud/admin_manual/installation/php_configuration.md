# Preparing PHP

Before installing Nextcloud Server, ensure your PHP environment is properly configured. This includes installing the correct PHP version, enabling required PHP modules, and adjusting important <span class="title-ref">php.ini</span> settings. This guide explains which PHP modules are necessary, which are recommended for optimal performance and compatibility, and how to configure your PHP environment for both web server and command-line usage.

> [!NOTE]
> You can safely ignore this chapter if you plan to use a turnkey Nextcloud Server installation method (such as AIO, Snap, NCP, or Community Docker). Those installation methods provide PHP environments that are already pre-configured for use with Nextcloud Server. For guidance regarding customizing PHP in those environments, refer to the documentation provided specifically for or by those install methods.

<div class="contents" data-local="" data-depth="2">

</div>

## PHP Installation

Refer to your OS distribution's documentation for instructions for establishing a base PHP installation. It may be possible to choose among several versions of PHP. Refer to `./system_requirements` to see which versions of PHP are supported by this release of Nextcloud Server. After completing a base PHP installation, follow the below guidance to configure your new PHP installation for your new Nextcloud Server deployment.

## Required PHP Modules

The following PHP modules **must** be installed and enabled for Nextcloud Server to function:

- <span class="title-ref">ctype</span> (included with PHP)
- <span class="title-ref">curl</span>
- <span class="title-ref">DOM</span>
- <span class="title-ref">fileinfo</span> (included with PHP)
- <span class="title-ref">filter</span> (only on Mageia and FreeBSD)
- <span class="title-ref">GD</span>
- <span class="title-ref">xml</span> (provides SimpleXML, XMLReader and XMLWriter; requires Linux package <span class="title-ref">libxml2</span> version \>= 2.7.0)
- <span class="title-ref">mbstring</span>
- <span class="title-ref">OpenSSL</span> (included with PHP)
- <span class="title-ref">posix</span>
- <span class="title-ref">session</span> (included with PHP)
- <span class="title-ref">zip</span>
- <span class="title-ref">zlib</span>

> [!NOTE]
> The PHP "xml" extension is commonly packaged as <span class="title-ref">php-xml</span> or shown as <span class="title-ref">libxml</span> by OS package managers. This extension provides the underlying libxml2 bindings and exposes SimpleXML, XMLReader and XMLWriter. Ensure the corresponding <span class="title-ref">php-xml</span> (or distribution-specific) package is installed so that SimpleXML, XMLReader and XMLWriter are available to PHP.

The <span class="title-ref">ctype</span>, <span class="title-ref">fileinfo</span>, and <span class="title-ref">OpenSSL</span> modules are generally included and enabled in PHP by default. Often some of the other required modules are automatically installed by OS distribution package managers.

**How to check if a module is enabled:**

- Run `php -m | grep -i <module_name>`. If you see output, the module is active.

> [!NOTE]
> The <span class="title-ref">filter</span> module is required only on Mageia and FreeBSD.

## Required PHP Database Connectors

Install the PHP connector module for the database you plan to use (choose one):

- <span class="title-ref">pdo_sqlite</span> (\>= 3, usually not recommended for performance reasons)
- <span class="title-ref">pdo_mysql</span> (MySQL/MariaDB)
- <span class="title-ref">pdo_pgsql</span> (PostgreSQL)

## Recommended General PHP Modules

These modules are not required, but are highly recommended to improve functionality or security:

- \`intl\`: Fixes sorting of non-ASCII characters and improves language translation performance.

- \`sodium\`: Provides Argon2 password hashing (needed if using PHP \< 8.4 and PHP was built without <span class="title-ref">libargon2</span>).

  > bcrypt will be used if Argon2 is unavailable, but if passwords were previously hashed with Argon2 (such as when migrating an existing Nextcloud Server installation to a new server environment) and this module is missing, accounts will not be able to log-in).

- \`sysvsem\`: Enables System V semaphores used by Nextcloud to coordinate preview generation across PHP processes. Recommended; if missing, previews still work but may be less reliable under heavy load.

## Recommended PHP Caching Modules

Memory caching is not required so these modules are not required, but are highly recommended for optimal performance and reliability. Choose and install your preferred combination of memory caching modules:

- <span class="title-ref">APCu</span> (\>= 4.0.6)
- <span class="title-ref">redis</span> / <span class="title-ref">phpredis</span> (\>= 2.2.6, required for Transactional File Locking)
- <span class="title-ref">memcached</span> (an older alternative to <span class="title-ref">redis</span> that is not recommended for new installations)

> [!NOTE]
> Memory caching is highly recommended for optimal performance. In most cases, a combination of <span class="title-ref">APCu</span> and <span class="title-ref">redis</span> are the best choice for new installations.

See `../configuration_server/caching_configuration` for configuration details.

## Recommended PHP CLI Modules

**For command-line processing** (optional):

- \`pcntl\`: Allows command interruption (e.g., via `ctrl-c`).

  > Ensure `pcntl_signal` and `pcntl_signal_dispatch` are *not* disabled in your <span class="title-ref">php.ini</span> by the `disable_functions` option.

**For command-line updater** (optional):

- \`phar\`: Required to run the updater with:

  > `sudo -E -u www-data php /var/www/nextcloud/updater/updater.phar`

## PHP Modules for Media Management

**Image meta data and orientation** (optional):

- \`exif\`: Image meta data loading and rotation

**Preview Generation** (optional):

- <span class="title-ref">imagick</span> (for image previews)
- <span class="title-ref">avconv</span> or <span class="title-ref">ffmpeg</span> (for video previews)
- OpenOffice or LibreOffice (for document previews)

> [!NOTE]
> If previewing PDF files fails with a "not authorized" error, you may need to adjust the <span class="title-ref">imagick</span> policy file. See <https://cromwell-intl.com/open-source/pdf-not-authorized.html>

See `../configuration_files/previews_configuration` for additional preview generation context.

## PHP Modules for Specific Applications

Some optional Nextcloud apps/functionality require additional modules. Install as needed:

- \`ldap\`: LDAP integration
- \`smbclient\`: SMB/CIFS integration (see `../configuration_files/external_storage/smb`)
- \`ftp\`: FTP storage or external user authentication
- \`imap\`: External user authentication

**Recommended/Optional:**

- \`gmp\`: SFTP storage

## PHP <span class="title-ref">ini</span> Settings

Adjust the following settings in your <span class="title-ref">php.ini</span> as needed for Nextcloud:

- `disable_functions`: Avoid disabling functions unless necessary.
- `max_execution_time`: See `../configuration_files/big_file_upload_configuration`
- `memory_limit`: Should be at least 512MB. See also `../configuration_files/big_file_upload_configuration`
- `opcache.enable` and related settings: See `../configuration_server/caching_configuration` and `server_tuning`
- `open_basedir`: See `harden_server`
- `upload_tmp_dir`: See `../configuration_files/big_file_upload_configuration`

## Notes on PHP <span class="title-ref">ini</span> Configuration

- **Multiple php.ini files:**

  > - You may need to configure settings in more than one <span class="title-ref">php.ini</span> file (e.g., for web server and CLI).
  >
  >   > - Web server:  
  >   >   <span class="title-ref">/etc/php/\<version\>/apache2/php.ini</span> or <span class="title-ref">/etc/php/\<version\>/fpm/php.ini</span>
  >   >
  >   > - CLI (used by Nextcloud CRON jobs):  
  >   >   <span class="title-ref">/etc/php/\<version\>/cli/php.ini</span>

- **Find which php.ini is active for each SAPI:**

  > - Use `php --ini` for CLI, or check `phpinfo()` in a web page.

- **Search for a parameter:**

  > - Run `grep -r <parameter_name> /etc/php` (e.g., `grep -r date.timezone /etc/php`)

- **Replace \`\<version\>\` with your actual PHP version (e.g., 8.1, 8.2, etc.).**

## PHP Module Quick Reference Table

<table style="width:97%;">
<colgroup>
<col style="width: 17%" />
<col style="width: 9%" />
<col style="width: 11%" />
<col style="width: 17%" />
<col style="width: 41%" />
</colgroup>
<thead>
<tr>
<th><p>Module</p></th>
<th><p>Required</p></th>
<th><p>Recommended</p></th>
<th><p>For Specific App</p></th>
<th><p>Description</p></th>
</tr>
</thead>
<tbody>
<tr>
<td><p>ctype</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Core functionality</p></td>
</tr>
<tr>
<td><p>curl</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>HTTP requests</p></td>
</tr>
<tr>
<td><p>DOM</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Document Object Model (XML/HTML handling)</p></td>
</tr>
<tr>
<td><p>fileinfo</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>File type detection</p></td>
</tr>
<tr>
<td><p>filter*</p></td>
<td><blockquote>
<p>✓*</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Data filtering and validation (Mageia/FreeBSD)</p></td>
</tr>
<tr>
<td><p>GD</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Image processing</p></td>
</tr>
<tr>
<td><p>xml</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>XML parsing (libxml2 &gt;= 2.7.0) — provides the php 'xml' extension which exposes SimpleXML, XMLReader and XMLWriter</p></td>
</tr>
<tr>
<td><p>mbstring</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Multibyte character handling</p></td>
</tr>
<tr>
<td><p>OpenSSL</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Secure communications</p></td>
</tr>
<tr>
<td><p>posix</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>POSIX functions</p></td>
</tr>
<tr>
<td><p>session</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Session support</p></td>
</tr>
<tr>
<td><p>zip</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Zip file handling</p></td>
</tr>
<tr>
<td><p>zlib</p></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td></td>
<td><p>Compression and decompression</p></td>
</tr>
<tr>
<td><p>intl</p></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td><p>Improves translations and sorting</p></td>
</tr>
<tr>
<td><p>sodium</p></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td><p>Argon2 password hashing</p></td>
</tr>
<tr>
<td><p>sysvsem</p></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td><p>System V semaphore support used to coordinate preview generation across PHP processes.</p></td>
</tr>
<tr>
<td><p>ldap</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td><p>LDAP integration</p></td>
</tr>
<tr>
<td><p>smbclient</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td><p>SMB/CIFS integration</p></td>
</tr>
<tr>
<td><p>ftp</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td><p>FTP storage/authentication</p></td>
</tr>
<tr>
<td><p>imap</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td><p>External user authentication</p></td>
</tr>
<tr>
<td><p>gmp</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓ (optional)</p>
</blockquote></td>
<td><p>SFTP storage</p></td>
</tr>
<tr>
<td><p>exif</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓ (optional)</p>
</blockquote></td>
<td><p>Image rotation in Pictures app</p></td>
</tr>
<tr>
<td><p>apcu</p></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td><p>Performance caching</p></td>
</tr>
<tr>
<td><p>memcached</p></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td><p>Performance caching</p></td>
</tr>
<tr>
<td><p>redis</p></td>
<td></td>
<td><blockquote>
<p>✓</p>
</blockquote></td>
<td></td>
<td><p>Transactional File Locking</p></td>
</tr>
<tr>
<td><p>imagick</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓ (optional)</p>
</blockquote></td>
<td><p>Image previews</p></td>
</tr>
<tr>
<td><p>avconv/ffmpeg</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓ (optional)</p>
</blockquote></td>
<td><p>Video previews</p></td>
</tr>
<tr>
<td><p>Open/LibreOffice</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓ (optional)</p>
</blockquote></td>
<td><p>Document previews</p></td>
</tr>
<tr>
<td><p>pcntl</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓ (optional)</p>
</blockquote></td>
<td><p>Command interruption in CLI</p></td>
</tr>
<tr>
<td><p>phar</p></td>
<td></td>
<td></td>
<td><blockquote>
<p>✓ (optional)</p>
</blockquote></td>
<td><p>Needed for command-line updater</p></td>
</tr>
</tbody>
</table>

\*The filter module is required only on Mageia and FreeBSD.

## Further Resources

- For more details on each module, consult the [official PHP documentation](https://php.net/manual/en/extensions.php).
- Refer to your OS distribution's documentation for the specifics of installing PHP modules in your environment.
- The words *extension* and *module* are interchangeable within PHP. We use the word *modules* in our documentation.
- Always restart your web server and PHP-FPM after making changes to an <span class="title-ref">php.ini</span> file or installed modules.
