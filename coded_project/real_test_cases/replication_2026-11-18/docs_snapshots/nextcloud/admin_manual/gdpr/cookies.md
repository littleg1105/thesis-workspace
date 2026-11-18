# Cookies

<div class="sectionauthor">

Björn Schießle \<<bjoern@nextcloud.com>\>

</div>

<div id="cookies">

Nextcloud only stores cookies needed for Nextcloud to work properly. All cookies comes from your Nextcloud server directly, no 3rd-party cookies will be sent to your system. Regarding GDPR, [only data which contain personal data are relevant](https://gdpr-info.eu/recitals/no-26/).

</div>

## Cookies stored by Nextcloud

<table>
<thead>
<tr>
<th>Cookie</th>
<th>Data Stored</th>
<th>Lifetime</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>Session cookie</p></td>
<td><dl>
<dt>- session ID</dt>
<dd>
<ul>
<li>secret token (used to decrypt the session on the server)</li>
</ul>
</dd>
</dl></td>
<td><p>24 minutes</p></td>
</tr>
<tr>
<td><p>Same-site cookies</p></td>
<td><dl>
<dt>no user-related data are stored,</dt>
<dd>
<p>all same-site cookies are the same for all users on all Nextcloud instances</p>
</dd>
</dl></td>
<td><p>forever</p></td>
</tr>
<tr>
<td><p>Remember-me cookie</p></td>
<td><dl>
<dt>- user id</dt>
<dd>
<ul>
<li>original session id</li>
<li>remember token</li>
</ul>
</dd>
</dl></td>
<td><dl>
<dt>15 days (can be</dt>
<dd>
<p>configured)</p>
</dd>
</dl></td>
</tr>
</tbody>
</table>

The same-site cookies are used to determine how a request reaches the Nextcloud server. We use them to prevent CSRF attacks. No identifiable information is stored in those. The rest of the cookies are strictly used to identify the user to the system.
