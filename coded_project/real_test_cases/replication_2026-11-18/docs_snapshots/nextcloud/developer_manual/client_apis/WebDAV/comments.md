# Comments

Comments have a PHP API within OCP and also via WebDAV. Basic documentation below.

## Endpoint

The Comments resource has an endpoint:

`` ` remote.php/comments/$OBJECTTYPE/$OBJECTID [/$COMMENTID] ``\`

The <span class="title-ref">ObjectID</span> endpoint accepts: \* <span class="title-ref">POST</span> for creating a comment \* <span class="title-ref">PROPFIND</span> to list comments, and also the read mark. You need to specify attributes in the request. \* <span class="title-ref">PROPPATCH</span> to update the read mark, property name: {<http://owncloud.org/ns%7DreadMarker> \* <span class="title-ref">REPORT</span> to search comments

The <span class="title-ref">CommentID</span> endpoint accepts: \* <span class="title-ref">PROPPATCH</span> to update the comment \* <span class="title-ref">DELETE</span> to delete it \* <span class="title-ref">PROPFIND</span> to list all properties

For a list of properties, see: <span class="title-ref">https://github.com/nextcloud/server/blob/master/apps/dav/lib/Comments/CommentNode.php#L108</span>

### Examples

REPORT request:

    curl -u user:pwd -i --data-binary "@report.xml" -X REPORT -H "Content-Type: text/xml" http://test.nextcloud.bla/master/remote.php/dav/comments/files/2156

report.xml your receive:

``` xml
<?xml version="1.0" encoding="utf-8" ?>
<D:report xmlns:D="DAV:" xmlns:oc="http://owncloud.org/ns" >
  <oc:limit>5</oc:limit>
  <oc:offset>0</oc:offset>
  <oc:datetime>2016-01-18 22:10:30</oc:datetime>
</D:report>
```

Example Output (without headers):

``` xml
<?xml version="1.0"?>
<d:multistatus xmlns:d="DAV:" xmlns:s="http://sabredav.org/ns" xmlns:cal="urn:ietf:params:xml:ns:caldav" xmlns:cs="http://calendarserver.org/ns/" xmlns:card="urn:ietf:params:xml:ns:carddav" xmlns:oc="http://owncloud.org/ns">
 <d:response>
  <oc:comment>
   <oc:id>3</oc:id>
   <oc:parentId>0</oc:parentId>
   <oc:topmostParentId>0</oc:topmostParentId>
   <oc:childrenCount>0</oc:childrenCount>
   <oc:message>first</oc:message>
   <oc:verb>comment</oc:verb>
   <oc:actorType>users</oc:actorType>
   <oc:actorId>master</oc:actorId>
   <oc:objectType>files</oc:objectType>
   <oc:objectId>2156</oc:objectId>
   <oc:creationDateTime>2016-01-18 22:01:16</oc:creationDateTime>
   <oc:latestChildDateTime>2016-01-20 14:01:24</oc:latestChildDateTime>
  </oc:comment>
 </d:response>
 <d:response>
  <oc:comment>
   <oc:id>2</oc:id>
   <oc:parentId>0</oc:parentId>
   <oc:topmostParentId>0</oc:topmostParentId>
   <oc:childrenCount>0</oc:childrenCount>
   <oc:message>first</oc:message>
   <oc:verb>comment</oc:verb>
   <oc:actorType>users</oc:actorType>
   <oc:actorId>master</oc:actorId>
   <oc:objectType>files</oc:objectType>
   <oc:objectId>2156</oc:objectId>
   <oc:creationDateTime>2016-01-18 22:01:12</oc:creationDateTime>
   <oc:latestChildDateTime>2016-01-20 14:01:24</oc:latestChildDateTime>
  </oc:comment>
 </d:response>
</d:multistatus>
```

If you want a real life example of use, the announcement center has comments implemented. See the comments related files in <span class="title-ref">https://github.com/nextcloud/announcementcenter/tree/master/js</span> for frontend matters. Backendwise <span class="title-ref">OCPCommentsICommentsManager</span> is mostly close for housekeeping. It was introduced in <https://github.com/nextcloud/announcementcenter/pull/12>, but there are also some follow up PRs.
