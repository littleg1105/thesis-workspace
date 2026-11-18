# Basic APIs

This document provides a quick overview of the WebDAV operations supported in Nextcloud, to keep things readable it won't go into many details for each operation, further information for each operation can be found in the corresponding RFC where applicable.

## WebDAV basics

The base url for all (authenticated) WebDAV operations for a Nextcloud instance is `/remote.php/dav`.

All requests need to provide authentication information, either as a basic auth header or by passing a set of valid session cookies.

If your Nextcloud installation uses an external auth provider (such as an OIDC server) you may have to create an app password. To do that, go to your personal security settings and create one. It will provide a username and password which you can use within the Basic Auth header.

### Public shares

The `/remote.php/dav` endpoint only allows authenticated access to WebDAV resources, for files shared using public link shares a different endpoint is provided which does not require authentication.

The base URL for public link shares is `/public.php/dav`, particularly for files: `/public.php/dav/files/{share_token}`. If a password is set for the share then a basic auth header must be sent with `anonymous` as the username and the share password as the password.

> [!NOTE]
> This endpoint for public shares is available since Nextcloud 29.

## Testing requests

### With curl

All WebDAV requests can be easily tested out using `curl` by specifying the request method (`GET`, `PROPFIND`, `PUT`, ...) and providing a request body where needed.

For example: you can perform a `PROPFIND` request to find files in a folder using:

``` bash
curl 'https://cloud.example.com/remote.php/dav/files/username/folder' \
  --user username:password \
  --request PROPFIND \
  --data '<?xml version="1.0" encoding="UTF-8"?>
    <d:propfind xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns" xmlns:nc="http://nextcloud.org/ns">
      <d:prop>
        <d:getlastmodified/>
        <d:getcontentlength/>
        <d:getcontenttype/>
        <oc:permissions/>
        <d:resourcetype/>
        <d:getetag/>
      </d:prop>
    </d:propfind>'
```

### Making requests in JavaScript

Here is a JavaScript code sample to get you started:

``` javascript
import { createClient } from 'webdav'
import { generateRemoteUrl } from '@nextcloud/router'
import { getCurrentUser } from '@nextcloud/auth'

const client = createClient(generateRemoteUrl('dav'))
const response = await client.getDirectoryContents(`/files/${getCurrentUser()?.uid}/folder`, {
    details: true,
    data: `<?xml version="1.0" encoding="UTF-8"?>
        <d:propfind xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns" xmlns:nc="http://nextcloud.org/ns">
            <d:prop>
                <d:getlastmodified/>
                <d:getcontentlength/>
                <d:getcontenttype/>
                <oc:permissions/>
                <d:resourcetype/>
                <d:getetag/>
            </d:prop>
        </d:propfind>`,
})
```

## Requesting properties

By default, a `PROPFIND` request will only return a small number of properties for each file: last modified date, file size, whether it's a folder, etag and mime type.

You can request additional properties by sending a request body with the `PROPFIND` request that lists all requested properties.

``` xml
<?xml version="1.0"?>
<d:propfind xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns" xmlns:nc="http://nextcloud.org/ns">
  <d:prop>
    <d:getlastmodified />
    <d:getetag />
    <d:getcontenttype />
    <d:resourcetype />
    <oc:fileid />
    <oc:permissions />
    <oc:size />
    <d:getcontentlength />
    <nc:has-preview />
    <oc:favorite />
    <oc:comments-unread />
    <oc:owner-display-name />
    <oc:share-types />
    <nc:contained-folder-count />
    <nc:contained-file-count />
  </d:prop>
</d:propfind>
```

### A note about namespaces URI

When building the body of your DAV request, you will request properties that are available under specific namespace URI. It is usual to declare prefixes for those namespace in the `d:propfind` element of the body.

Here is the list of available namespace:

| URI                                         | Prefix |
|---------------------------------------------|--------|
| DAV:                                        | d      |
| <http://owncloud.org/ns>                    | oc     |
| <http://nextcloud.org/ns>                   | nc     |
| <http://open-collaboration-services.org/ns> | ocs    |
| <http://open-cloud-mesh.org/ns>             | ocm    |

And here is how it should look in your DAV request:

``` xml
<?xml version="1.0"?>
    <d:propfind
        xmlns:d="DAV:"
        xmlns:oc="http://owncloud.org/ns"
        xmlns:nc="http://nextcloud.org/ns"
        xmlns:ocs="http://open-collaboration-services.org/ns">
        xmlns:ocm="http://open-cloud-mesh.org/ns">
    ...
```

### Supported properties

<table style="width:99%;">
<colgroup>
<col style="width: 18%" />
<col style="width: 29%" />
<col style="width: 51%" />
</colgroup>
<thead>
<tr>
<th><blockquote>
<p>Property</p>
</blockquote></th>
<th><blockquote>
<p>Description</p>
</blockquote></th>
<th><blockquote>
<p>Example</p>
</blockquote></th>
</tr>
</thead>
<tbody>
<tr>
<td><p>&lt;d:creationdate /&gt;</p></td>
<td><p>The creation date of the node.</p></td>
<td><p><code>1970-01-01T00:00:00+00:00</code></p></td>
</tr>
<tr>
<td><p>&lt;d:getlastmodified /&gt;</p></td>
<td><p>The latest modification time.</p></td>
<td><p><code>Wed, 20 Jul 2022 05:12:23 GMT</code></p></td>
</tr>
<tr>
<td><p>&lt;d:getetag /&gt;</p></td>
<td><p>The file's etag.</p></td>
<td><p><code>&amp;quot;6436d084d4805&amp;quot;</code></p></td>
</tr>
<tr>
<td><p>&lt;d:getcontenttype /&gt;</p></td>
<td><p>The mime type of the file.</p></td>
<td><p><code>image/jpeg</code></p></td>
</tr>
<tr>
<td><p>&lt;d:resourcetype /&gt;</p></td>
<td><p>Specifies the nature of the resource.</p></td>
<td><p><code>&lt;d:collection /&gt;</code> for a folder</p></td>
</tr>
<tr>
<td><p>&lt;d:getcontentlength /&gt;</p></td>
<td><p>The size if it is a file in bytes.</p></td>
<td><p><code>3030237</code></p></td>
</tr>
<tr>
<td><p>&lt;d:getcontentlanguage /&gt;</p></td>
<td><p>The language of the content.</p></td>
<td><p><code>en</code></p></td>
</tr>
<tr>
<td><p>&lt;d:displayname /&gt;</p></td>
<td><p>A name suitable for presentation.</p></td>
<td><p><code>File name</code></p></td>
</tr>
<tr>
<td><p>&lt;d:lockdiscovery /&gt;</p></td>
<td><div class="line-block">Dummy endpoint for class 2 WebDAV support.<br />
Should return the list of lock, but<br />
always return an empty response.</div></td>
<td><p><code>&lt;d:lockdiscovery /&gt;</code></p></td>
</tr>
<tr>
<td><p>&lt;d:quota-available-bytes /&gt;</p></td>
<td><p>Amount of available bytes in the folder.</p></td>
<td><div class="line-block"><code>3950773</code><br />
<code>-1</code> Uncomputed free space.<br />
<code>-2</code> Unknown free space.<br />
<code>-3</code> Unlimited free space.</div></td>
</tr>
<tr>
<td><p>&lt;d:quota-used-bytes /&gt;</p></td>
<td><p>Amount of bytes used in the folder.</p></td>
<td><p><code>3950773</code></p></td>
</tr>
<tr>
<td><p>&lt;d:supportedlock /&gt;</p></td>
<td><div class="line-block">Dummy endpoint for class 2 WebDAV support.<br />
Always provide the same lock capabilities.</div></td>
<td><div class="sourceCode" id="cb1"><pre class="sourceCode XML"><code class="sourceCode xml"><span id="cb1-1"><a href="#cb1-1" aria-hidden="true" tabindex="-1"></a>&lt;<span class="kw">d:lockentry</span>&gt;</span>
<span id="cb1-2"><a href="#cb1-2" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">d:lockscope</span>&gt;&lt;<span class="kw">d:exclusive</span> /&gt;&lt;/<span class="kw">d:lockscope</span>&gt;</span>
<span id="cb1-3"><a href="#cb1-3" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">d:locktype</span>&gt;&lt;<span class="kw">d:write</span> /&gt;&lt;/<span class="kw">d:locktype</span>&gt;&lt;/<span class="kw">d:lockentry</span>&gt;</span>
<span id="cb1-4"><a href="#cb1-4" aria-hidden="true" tabindex="-1"></a>&lt;/<span class="kw">d:lockentry</span>&gt;</span></code></pre></div>
<div class="sourceCode" id="cb2"><pre class="sourceCode XML"><code class="sourceCode xml"><span id="cb2-1"><a href="#cb2-1" aria-hidden="true" tabindex="-1"></a>&lt;<span class="kw">d:lockentry</span>&gt;</span>
<span id="cb2-2"><a href="#cb2-2" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">d:lockscope</span>&gt;&lt;<span class="kw">d:shared</span> /&gt;&lt;/<span class="kw">d:lockscope</span>&gt;</span>
<span id="cb2-3"><a href="#cb2-3" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">d:locktype</span>&gt;&lt;<span class="kw">d:write</span> /&gt;&lt;/<span class="kw">d:locktype</span>&gt;&lt;/<span class="kw">d:lockentry</span>&gt;</span>
<span id="cb2-4"><a href="#cb2-4" aria-hidden="true" tabindex="-1"></a>&lt;/<span class="kw">d:lockentry</span>&gt;</span></code></pre></div></td>
</tr>
<tr>
<td><p>&lt;oc:id /&gt;</p></td>
<td><div class="line-block">The fileid namespaced by the instance id.<br />
Globally unique.</div></td>
<td><p><code>00000007oc9l3j5ur4db</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:fileid /&gt;</p></td>
<td><p>The unique id for the file within the instance.</p></td>
<td><p><code>7</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:downloadURL /&gt;</p></td>
<td><div class="line-block">A URL to directly download the file from a<br />
storage. No storage implements that yet.</div></td>
<td></td>
</tr>
<tr>
<td><p>&lt;oc:permissions /&gt;</p></td>
<td><div class="line-block">The permissions that the user has over the<br />
file or folder. The value is a string<br />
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
e.g. a shared folder. If so, then the node<br />
can only be unshared and not deleted.</div></td>
<td><p><code>true</code> or <code>false</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:tags /&gt;</p></td>
<td><p>List of user specified tags.</p></td>
<td><p><code>&lt;oc:tag&gt;test&lt;/oc:tag&gt;</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:favorite /&gt;</p></td>
<td><p>The favorite state.</p></td>
<td><div class="line-block"><code>0</code> for not favourited<br />
<code>1</code> for favourited</div></td>
</tr>
<tr>
<td><p>&lt;oc:comments-href /&gt;</p></td>
<td><p>The DAV endpoint to fetch the comments.</p></td>
<td><p><code>/remote.php/dav/comments/files/{fileId}</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:comments-count /&gt;</p></td>
<td><p>The number of comments.</p></td>
<td><p><code>2</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:comments-unread /&gt;</p></td>
<td><p>The number of unread comments.</p></td>
<td><p><code>0</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:owner-id /&gt;</p></td>
<td><p>The user id of the owner of a shared file.</p></td>
<td><p><code>alice</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:owner-display-name /&gt;</p></td>
<td><p>The display name of the owner of a shared file.</p></td>
<td><p><code>Alice</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:share-types /&gt;</p></td>
<td><p>XML array of share types.</p></td>
<td><div class="line-block"><code>&lt;oc:share-type&gt;{shareTypeId}&lt;/oc:share-type&gt;</code><br />
<code>0</code> = User<br />
<code>1</code> = Group<br />
<code>3</code> = Public link<br />
<code>4</code> = Email<br />
<code>6</code> = Federated cloud share<br />
<code>7</code> = Circle<br />
<code>8</code> = Guest<br />
<code>9</code> = Remote group<br />
<code>10</code> = Talk conversation<br />
<code>12</code> = Deck<br />
<code>15</code> = Science mesh</div></td>
</tr>
<tr>
<td><p>&lt;ocs:share-permissions /&gt;</p></td>
<td><div class="line-block">The permissions that the<br />
user has over the share.</div></td>
<td><div class="line-block"><code>1</code> = Read<br />
<code>2</code> = Update<br />
<code>4</code> = Create<br />
<code>8</code> = Delete<br />
<code>16</code> = Share<br />
<code>31</code> = All</div></td>
</tr>
<tr>
<td><p>&lt;ocm:share-permissions /&gt;</p></td>
<td><div class="line-block">The permissions that the user has<br />
over the share as a JSON array.</div></td>
<td><p><code>["share", "read", "write"]</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:share-attributes /&gt;</p></td>
<td><p>User set attributes as a JSON array.</p></td>
<td><p><code>[{ "scope" =&gt; &lt;string&gt;, "key" =&gt; &lt;string&gt;, "value" =&gt; &lt;bool&gt; }]</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:sharees /&gt;</p></td>
<td><p>The list of share recipient.</p></td>
<td><div class="sourceCode" id="cb3"><pre class="sourceCode XML"><code class="sourceCode xml"><span id="cb3-1"><a href="#cb3-1" aria-hidden="true" tabindex="-1"></a>&lt;<span class="kw">nc:sharee</span>&gt;</span>
<span id="cb3-2"><a href="#cb3-2" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">nc:id</span>&gt;alice&lt;/<span class="kw">nc:id</span>&gt;</span>
<span id="cb3-3"><a href="#cb3-3" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">nc:display-name</span>&gt;Alice&lt;/<span class="kw">nc:display-name</span>&gt;</span>
<span id="cb3-4"><a href="#cb3-4" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">nc:type</span>&gt;0&lt;/<span class="kw">nc:type</span>&gt;</span>
<span id="cb3-5"><a href="#cb3-5" aria-hidden="true" tabindex="-1"></a>&lt;/<span class="kw">nc:sharee</span>&gt;</span></code></pre></div></td>
</tr>
<tr>
<td><p>&lt;oc:checksums /&gt;</p></td>
<td><div class="line-block">An array of checksums stored in the DB by<br />
other clients. Currently used algorithms are:<br />
<code>MD5</code>, <code>SHA1</code>, <code>SHA256</code>, <code>SHA3-256</code>,<br />
and <code>Adler32</code>.</div></td>
<td><p><code>&lt;oc:checksum&gt;md5:04c36b75222cd9fd47f2607333029106&lt;/oc:checksum&gt;</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:has-preview /&gt;</p></td>
<td><p>Whether a preview of the file is available.</p></td>
<td><p><code>true</code> or <code>false</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:hidden&gt;</p></td>
<td><div class="line-block">Defines if a file should be hidden<br />
Currently only used for live photos</div></td>
<td><p><code>true</code> or <code>false</code></p></td>
</tr>
<tr>
<td><p>&lt;oc:size /&gt;</p></td>
<td><div class="line-block">Unlike <code>getcontentlength</code>, this property<br />
also works for folders, reporting the size of<br />
everything in the folder. Size is in bytes.</div></td>
<td><p><code>127815235</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:rich-workspace-file /&gt;</p></td>
<td><p>The id of the workspace file.</p></td>
<td><p><span class="title-ref">3456</span></p></td>
</tr>
<tr>
<td><p>&lt;nc:rich-workspace /&gt;</p></td>
<td><p>The content of the workspace file.</p></td>
<td></td>
</tr>
<tr>
<td><p>&lt;nc:upload_time /&gt;</p></td>
<td><p>Date this file was uploaded.</p></td>
<td><p><code>1675789581</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:note /&gt;</p></td>
<td><p>Share note.</p></td>
<td></td>
</tr>
<tr>
<td><p>&lt;nc:contained-folder-count /&gt;</p></td>
<td><div class="line-block">The number of folders directly contained<br />
in the folder (not recursively).</div></td>
<td></td>
</tr>
<tr>
<td><p>&lt;nc:contained-file-count /&gt;</p></td>
<td><div class="line-block">The number of files directly contained<br />
in the folder (not recursively).</div></td>
<td></td>
</tr>
<tr>
<td><p>&lt;nc:data-fingerprint /&gt;</p></td>
<td><div class="line-block">Used by the clients to find out<br />
if a backup has been restored.</div></td>
<td></td>
</tr>
<tr>
<td><p>&lt;nc:acl-enabled&gt;</p></td>
<td><p>Whether ACL is enabled for this group folder.</p></td>
<td><p><code>1</code> or <code>0</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:acl-can-manage&gt;</p></td>
<td><p>Whether the current user can manager ACL.</p></td>
<td><p><code>1</code> or <code>0</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:acl-list&gt;</p></td>
<td><p>Array of ACL rules.</p></td>
<td><div class="sourceCode" id="cb4"><pre class="sourceCode XML"><code class="sourceCode xml"><span id="cb4-1"><a href="#cb4-1" aria-hidden="true" tabindex="-1"></a>&lt;<span class="kw">nc:acl</span>&gt;</span>
<span id="cb4-2"><a href="#cb4-2" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">nc:acl-mapping-type</span>&gt;group&lt;/<span class="kw">nc:acl-mapping-type</span>&gt;</span>
<span id="cb4-3"><a href="#cb4-3" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">nc:acl-mapping-id</span>&gt;admin&lt;/<span class="kw">nc:acl-mapping-id</span>&gt;</span>
<span id="cb4-4"><a href="#cb4-4" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">nc:acl-mapping-display-name</span>&gt;admin&lt;/<span class="kw">nc:acl-mapping-display-name</span>&gt;</span>
<span id="cb4-5"><a href="#cb4-5" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">nc:acl-mask</span>&gt;20&lt;/<span class="kw">nc:acl-mask</span>&gt;</span>
<span id="cb4-6"><a href="#cb4-6" aria-hidden="true" tabindex="-1"></a>  &lt;<span class="kw">nc:acl-permissions</span>&gt;15&lt;/<span class="kw">nc:acl-permissions</span>&gt;</span>
<span id="cb4-7"><a href="#cb4-7" aria-hidden="true" tabindex="-1"></a>&lt;/<span class="kw">nc:acl</span>&gt;</span></code></pre></div></td>
</tr>
<tr>
<td><p>&lt;nc:inherited-acl-list&gt;</p></td>
<td><p>Array of ACL rules from the parents folders</p></td>
<td><p>See &lt;nc:acl-list&gt;</p></td>
</tr>
<tr>
<td><p>&lt;nc:group-folder-id&gt;</p></td>
<td><p>Numerical id of that group folder.</p></td>
<td><p><code>1</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:lock&gt;</p></td>
<td><p>Whether the file is locked.</p></td>
<td><p><code>1</code> or <code>0</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:lock-owner-type&gt;</p></td>
<td><p>Type of the owner of the lock.</p></td>
<td><div class="line-block"><code>0</code> = User<br />
<code>1</code> = Office or Text<br />
<code>2</code> = WebDAV</div></td>
</tr>
<tr>
<td><p>&lt;nc:lock-owner&gt;</p></td>
<td><p>User id of the owner of the lock.</p></td>
<td><p><code>alice</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:lock-owner-displayname&gt;</p></td>
<td><p>Display name of the owner of the lock.</p></td>
<td><p><code>Alice</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:lock-owner-editor&gt;</p></td>
<td><p>App id of an app owned lock.</p></td>
<td></td>
</tr>
<tr>
<td><p>&lt;nc:lock-time&gt;</p></td>
<td><p>Date when the lock was created as a timestamp.</p></td>
<td><p><code>1675789581</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:lock-timeout&gt;</p></td>
<td><p>TTL of the lock in seconds staring from the creation time.</p></td>
<td><p><code>0</code> = No timeout</p></td>
</tr>
<tr>
<td><p>&lt;nc:lock-token&gt;</p></td>
<td><p>The token of the lock.</p></td>
<td><p><code>files_lock/0e53dfb6-61b4-46f0-b38e-d9a428292998</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:reminder-due-date&gt;</p></td>
<td><div class="line-block">The due date of the reminder<br />
as an ISO 8601 formatted string.</div></td>
<td><p><code>1970-01-01T00:00:00+00:00</code></p></td>
</tr>
<tr>
<td><p>&lt;nc:version-label /&gt;</p></td>
<td><p>The user-set label for a file.</p></td>
<td></td>
</tr>
<tr>
<td><p>&lt;nc:version-author /&gt;</p></td>
<td><p>The author's id of a specified file version.</p></td>
<td><p><code>admin</code>, <code>jane</code>, <code>thisAuthorsID</code></p></td>
</tr>
</tbody>
</table>

## Listing folders ([rfc4918](https://tools.ietf.org/html/rfc4918))

The contents of a folder can be listed by sending a `PROPFIND` request to the folder.

    PROPFIND remote.php/dav/files/user/path/to/folder

### Getting properties for just the folder

You can request properties of a folder without also getting the folder contents by adding a `Depth: 0` header to the request.

## Downloading files

> [!NOTE]
> For shared files this only works if the download permission was not denied by the sharer.

A file can be downloaded by sending a `GET` request to the WebDAV url of the file.

    GET remote.php/dav/files/user/path/to/file

## Downloading folders

> [!NOTE]
> The `GET` method is not defined by the WebDAV standard, this is a Nextcloud specific WebDAV extension.

> [!NOTE]
> For shared folders this only works if the download permission was not denied by the sharer.

A folder can be downloaded as an archive by sending a `GET` request to the WebDAV URL of the folder. The `Accept` header must be set and contain the MIME type for ZIP archives (`application/zip`) or tarballs (`application/x-tar`).

    GET remote.php/dav/files/user/path/to/folder
    Accept: application/zip

Optionally it is possible to only include some files from the folder in the archive by providing the files using the custom `X-NC-Files` header:

    GET remote.php/dav/files/user/path/to/folder
    Accept: application/zip
    X-NC-Files: document.txt
    X-NC-Files: image.png

As setting headers is not possible with HTML links it is also possible to provide this both options as query parameters. In this case the `Accept` header value must be passed as the `accept` query parameter. The optional files list can be provided as a JSON encoded array through the `files` query parameter.

    GET remote.php/dav/files/user/path/to/folder?accept=zip&files=["image.png","document.txt"]

## Uploading files

A file can be uploaded by sending a `PUT` request to the file and sending the raw file contents as the request body.

    PUT remote.php/dav/files/user/path/to/file

Any existing file will be overwritten by the request.

## Creating folders ([rfc4918](https://tools.ietf.org/html/rfc4918))

A folder can be created by sending a `MKCOL` request to the folder.

    MKCOL remote.php/dav/files/user/path/to/new/folder

## Deleting files and folders ([rfc4918](https://tools.ietf.org/html/rfc4918))

A file or folder can be deleted by sending a `DELETE` request to the file or folder.

    DELETE remote.php/dav/files/user/path/to/file

When deleting a folder, its contents will be deleted recursively.

## Moving files and folders ([rfc4918](https://tools.ietf.org/html/rfc4918))

A file or folder can be moved by sending a `MOVE` request to the file or folder and specifying the destination in the `Destination` header as full url.

    MOVE remote.php/dav/files/user/path/to/file
    Destination: https://cloud.example/remote.php/dav/files/user/new/location

The overwrite behavior of the move can be controlled by setting the `Overwrite` head to `T` or `F` to enable or disable overwriting respectively.

## Copying files and folders ([rfc4918](https://tools.ietf.org/html/rfc4918))

A file or folder can be copied by sending a `COPY` request to the file or folder and specifying the destination in the `Destination` header as full url.

    COPY remote.php/dav/files/user/path/to/file
    Destination: https://cloud.example/remote.php/dav/files/user/new/location

The overwrite behavior of the copy can be controlled by setting the `Overwrite` head to `T` or `F` to enable or disable overwriting respectively.

## Settings favorites

A file or folder can be marked as favorite by sending a `PROPPATCH` request to the file or folder and setting the `oc-favorite` property

``` xml
PROPPATCH remote.php/dav/files/user/path/to/file
<?xml version="1.0"?>
<d:propertyupdate xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns">
  <d:set>
    <d:prop>
      <oc:favorite>1</oc:favorite>
    </d:prop>
  </d:set>
</d:propertyupdate>
```

Setting the `oc:favorite` property to `1` marks a file as favorite, setting it to `0` un-marks it as favorite.

## Listing favorites

Favorites for a user can be retrieved by sending a `REPORT` request and specifying `oc:favorite` as a filter

``` xml
REPORT remote.php/dav/files/user/path/to/folder
<?xml version="1.0"?>
<oc:filter-files  xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns" xmlns:nc="http://nextcloud.org/ns">
     <oc:filter-rules>
         <oc:favorite>1</oc:favorite>
     </oc:filter-rules>
 </oc:filter-files>
```

File properties can be requested by adding a `<d:prop/>` element to the request listing the requested properties in the same way as it would be done for a `PROPFIND` request.

When listing favorites, the request will find all favorites in the folder recursively, all favorites for a user can be found by sending the request to `remote.php/dav/files/user`

## Special Headers

### Request Headers

You can set some special headers that Nextcloud will interpret.

<table style="width:99%;">
<colgroup>
<col style="width: 17%" />
<col style="width: 49%" />
<col style="width: 32%" />
</colgroup>
<thead>
<tr>
<th><blockquote>
<p>Header</p>
</blockquote></th>
<th><blockquote>
<p>Description</p>
</blockquote></th>
<th><blockquote>
<p>Example</p>
</blockquote></th>
</tr>
</thead>
<tbody>
<tr>
<td><p>X-OC-MTime</p></td>
<td><div class="line-block">Allow to specify a modification time.<br />
The response will contain the header <code>X-OC-MTime: accepted</code><br />
if the mtime was accepted.</div></td>
<td><p><code>1675789581</code></p></td>
</tr>
<tr>
<td><p>X-OC-CTime</p></td>
<td><div class="line-block">Allow to specify a creation time.<br />
The response will contain the header <code>X-OC-CTime: accepted</code><br />
if the mtime was accepted.</div></td>
<td><p><code>1675789581</code></p></td>
</tr>
<tr>
<td><p>OC-Checksum</p></td>
<td><div class="line-block">A checksum that will be stored in the DB.<br />
The server will not do any sort of validation.<br />
Currently used algorithms are <code>MD5</code>, <code>SHA1</code>, <code>SHA256</code>,<br />
<code>SHA3-256</code>, <code>Adler32</code>.</div></td>
<td><p><code>md5:04c36b75222cd9fd47f2607333029106</code></p></td>
</tr>
<tr>
<td><p>X-Hash</p></td>
<td><div class="line-block">Allow to request the file's hash from the server.<br />
The server will return the hash in a header named either:<br />
<code>X-Hash-MD5</code>, <code>X-Hash-SHA1</code>, or <code>X-Hash-SHA256</code>.</div></td>
<td><p><code>md5</code>, <code>sha1</code>, or <code>sha256</code></p></td>
</tr>
<tr>
<td><p>OC-Total-Length</p></td>
<td><div class="line-block">Contains the total size of the file during a chunk upload.<br />
This allow the server to abort faster if the remaining<br />
user's quota is not enough.</div></td>
<td><p><code>4052412</code></p></td>
</tr>
<tr>
<td><p>X-NC-WebDAV-AutoMkcol</p></td>
<td><div class="line-block">When set to <code>1</code>, instructs the server to automatically<br />
create any missing parent directories when uploading a file.</div></td>
<td></td>
</tr>
<tr>
<td><p>OC-Chunked</p>
<p>(deprecated)</p></td>
<td><div class="line-block">Used for legacy chunk upload to differentiate a regular<br />
upload from a chunked upload. It allowed checking for quota<br />
and various other things. Nowadays, you need to provide the<br />
<code>OC-Total-Length</code> header on the <code>PUT</code> requests instead.</div></td>
<td><p>Deprecated ⚠️ |</p>
<p>You do not have to provide this anymore</p></td>
</tr>
</tbody>
</table>

## Response Headers

<table style="width:99%;">
<colgroup>
<col style="width: 11%" />
<col style="width: 47%" />
<col style="width: 40%" />
</colgroup>
<thead>
<tr>
<th><blockquote>
<p>Header</p>
</blockquote></th>
<th><blockquote>
<p>Description</p>
</blockquote></th>
<th><blockquote>
<p>Example</p>
</blockquote></th>
</tr>
</thead>
<tbody>
<tr>
<td><p>OC-Etag</p></td>
<td><div class="line-block">On creation, move and copy,<br />
the response contain the etag of the file.</div></td>
<td><p><code>"50ef2eba7b74aa84feff013efee2a5ef"</code></p></td>
</tr>
<tr>
<td><p>OC-FileId</p></td>
<td><div class="line-block">On creation, move and copy,<br />
the response contain the fileid of the file.</div></td>
<td><div class="line-block">Format: <code>&lt;padded-id&gt;&lt;instance-id&gt;</code>.<br />
Example: <code>00000259oczn5x60nrdu</code></div></td>
</tr>
</tbody>
</table>
