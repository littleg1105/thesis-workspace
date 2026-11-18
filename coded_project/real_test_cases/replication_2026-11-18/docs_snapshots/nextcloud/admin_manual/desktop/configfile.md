# Configuration File

The Nextcloud Client reads a configuration file. You can locate this configuration file as follows:

On Linux distributions:  
`$HOME/.config/Nextcloud/nextcloud.cfg`

On Microsoft Windows systems:  
`%APPDATA%\Nextcloud\nextcloud.cfg`

On macOS systems:  
`$HOME/Library/Preferences/Nextcloud/nextcloud.cfg`

The configuration file contains settings using the Microsoft Windows .ini file format. You can overwrite changes using the Nextcloud configuration dialog.

> [!NOTE]
> Use caution when making changes to the Nextcloud Client configuration file. Incorrect settings can produce unintended results.

Some interesting values that can be set on the configuration file are:

<table style="width:99%;">
<colgroup>
<col style="width: 21%" />
<col style="width: 13%" />
<col style="width: 65%" />
</colgroup>
<thead>
<tr>
<th colspan="3"><code>[Nextcloud]</code> section</th>
</tr>
</thead>
<tbody>
<tr>
<td>Variable</td>
<td>Default</td>
<td>Meaning</td>
</tr>
<tr>
<td><code>remotePollInterval</code></td>
<td><code>30000</code> (30 sec)</td>
<td>Specifies the poll time for the remote repository in milliseconds.</td>
</tr>
<tr>
<td><code>forceSyncInterval</code></td>
<td><code>7200000</code> (2 hr)</td>
<td>The duration of no activity after which a synchronization run shall be triggered automatically.</td>
</tr>
<tr>
<td><code>fullLocalDiscoveryInterval</code></td>
<td><code>3600000</code> (1 hr)</td>
<td>The interval after which the next synchronization will perform a full local discovery.</td>
</tr>
<tr>
<td><code>notificationRefreshInterval</code></td>
<td><code>60000</code> (1 min)</td>
<td>Specifies the default interval of checking for new server notifications in milliseconds.</td>
</tr>
</tbody>
</table>

<table style="width:99%;">
<colgroup>
<col style="width: 20%" />
<col style="width: 16%" />
<col style="width: 62%" />
</colgroup>
<thead>
<tr>
<th colspan="3"><code>[General]</code> section</th>
</tr>
</thead>
<tbody>
<tr>
<td>Variable</td>
<td>Default</td>
<td>Meaning</td>
</tr>
<tr>
<td><code>chunkSize</code></td>
<td><code>10000000</code> (10 MB)</td>
<td>Specifies the chunk size of uploaded files in bytes. The client will dynamically adjust this size within the maximum and minimum bounds (see below).</td>
</tr>
<tr>
<td><code>forceLoginV2</code></td>
<td><code>false</code></td>
<td>If the client should force the new login flow, even though some circumstances might need the old flow.</td>
</tr>
<tr>
<td><code>minChunkSize</code></td>
<td><code>5000000</code> (5 MB)</td>
<td>Specifies the minimum chunk size of uploaded files in bytes.</td>
</tr>
<tr>
<td><code>maxChunkSize</code></td>
<td><code>5000000000</code> (5000 MB)</td>
<td>Specifies the maximum chunk size of uploaded files in bytes.</td>
</tr>
<tr>
<td><code>targetChunkUploadDuration</code></td>
<td><code>60000</code> (1 minute)</td>
<td>Target duration in milliseconds for chunk uploads. The client adjusts the chunk size until each chunk upload takes approximately this long. Set to 0 to disable dynamic chunk sizing.</td>
</tr>
<tr>
<td><code>promptDeleteAllFiles</code></td>
<td><code>false</code></td>
<td>If a UI prompt should ask for confirmation if it was detected that all files and folders were deleted.</td>
</tr>
<tr>
<td><code>timeout</code></td>
<td><code>300</code></td>
<td>The timeout for network connections in seconds.</td>
</tr>
<tr>
<td><code>moveToTrash</code></td>
<td><code>false</code></td>
<td>If non-locally deleted files should be moved to trash instead of deleting them completely.</td>
</tr>
<tr>
<td><code>showExperimentalOptions</code></td>
<td><code>false</code></td>
<td>Whether to show experimental options that are still undergoing testing in the user interface. Turning this on does not enable experimental behavior on its own. It does enable user interface options that can be used to opt in to experimental features.</td>
</tr>
<tr>
<td><code>showMainDialogAsNormalWindow</code></td>
<td><code>false</code></td>
<td>Whether the main dialog should be shown as a normal window even if tray icons are available.</td>
</tr>
</tbody>
</table>

<table style="width:99%;">
<colgroup>
<col style="width: 21%" />
<col style="width: 10%" />
<col style="width: 67%" />
</colgroup>
<thead>
<tr>
<th colspan="3"><code>[Proxy]</code> section</th>
</tr>
</thead>
<tbody>
<tr>
<td>Variable</td>
<td>Default</td>
<td>Meaning</td>
</tr>
<tr>
<td><code>host</code></td>
<td><code>127.0.0.1</code></td>
<td>The address of the proxy server.</td>
</tr>
<tr>
<td><code>port</code></td>
<td><code>8080</code></td>
<td>The port were the proxy is listening.</td>
</tr>
<tr>
<td rowspan="4"><code>type</code></td>
<td rowspan="4"><code>2</code></td>
<td><code>0</code> for System Proxy.</td>
</tr>
<tr>
<td><code>1</code> for SOCKS5 Proxy.</td>
</tr>
<tr>
<td><code>2</code> for No Proxy.</td>
</tr>
<tr>
<td><code>3</code> for HTTP(S) Proxy.</td>
</tr>
</tbody>
</table>
