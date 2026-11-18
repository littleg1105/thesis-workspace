# Passages for story NC-RP-003

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Additional configuration options via occ > Administrative Group mapping

Section: User authentication with LDAP > Additional configuration options via occ > Administrative Group mapping

should be set against to the targeted config's ldapAdminGroup: # Reset an admin group mapping via set-config
    occ ldap:set-config $configId ldapAdminGroup ""
    # Example
    occ ldap:set-config s01 ldapAdminGroup ""

> [!TIP]
> To have more than one administrative groups in a connection, create a holding group in your LDAP directory that contains the single groups as nested members, and promote this one.

## Source 2: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Advanced settings

Section: User authentication with LDAP > Advanced settings

The LDAP Advanced Setting section contains options that are not needed for a working connection. This provides controls to disable the current configuration, configure replica hosts, and various performance-enhancing options.

The Advanced Settings are structured into four parts:

- Connection Settings
- Directory Settings
- Special Attributes
- User Profile Attributes

## Source 3: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Advanced settings > Directory settings

Section: User authentication with LDAP > Advanced settings > Directory settings

Base DN in the Basic setting. You can specify multiple base trees, one in each line. - Example: *cn=barcelona,dc=my-company,dc=com*\
  *cn=madrid,dc=my-company,dc=com*

Group Search Attributes:  
These attributes are used when a search for groups is done, for example in the share dialogue. By default the group display name attribute as specified above is used. Multiple attributes can be given, one in each line.

If you override the default, the group display name attribute will not be taken into account, unless you specify it as well.

- Example:

*cn*\
  *description*

Group Member association:  
The attribute that is used to indicate group memberships, i.e. the attribute used by LDAP groups to refer to their users.

Nextcloud detects the value automatically. You should only change it if you have a very valid reason and know what you are doing.

- Example: *uniquemember*

Nested groups:  
Enable group member retrieval from sub groups.

To allow user listing and login from nested groups, please see **User listing and login per nested groups** in the section **Troubleshooting, Tips and Tricks**.

Enable LDAP password changes per user:  
Allow LDAP users to change their password and allow Super Administrators and Group Administrators to change the password of their LDAP users.

To enable this feature, the following requirements have to be met:

- General requirements:

> - Access control policies must be configured on the LDAP server to grant permissions for password changes. The User DN as configured in *Server Settings* needs to have write permissions in order to update the userPassword attribute.
> - Passwords are sent in plaintext to the LDAP server. Therefore, transport encryption must be used for the communication between Nextcloud and the LDAP server, e.g. employ LDAPS.
> - Enabling password hashing on the LDAP server is highly recommended. While Active Directory stores passwords in a one-way format by default, OpenLDAP users could configure the `ppolicy_hash_cleartext` directive of the ppolicy overlay that ships with OpenLDAP.

- Additional requirements for Active Directory:

## Source 4: admin_manual/configuration_user/user_auth_ldap.md > User authentication with LDAP > Configuration > Login attributes tab

Section: User authentication with LDAP > Configuration > Login attributes tab

The settings in the Login Attributes tab determine which LDAP users can log in to your Nextcloud system and which attribute or attributes the provided login name is matched against (e.g. LDAP/AD username, email address). You may select multiple user details. (You may bypass the form fields and enter a raw LDAP filter if you prefer.)

You may override your User Filter settings on the Users tab by using a raw LDAP filter.

<figure>
<img src="../images/ldap-wizard-3-login.png" alt="Login filter" />
</figure>

LDAP Username:  
If this value is checked, the login value will be compared to the username in the LDAP directory. The corresponding attribute, usually *uid* or *samaccountname* will be detected automatically by Nextcloud.

LDAP Email Address:  
If this value is checked, the login value will be compared to an email address in the LDAP directory; specifically, the *mailPrimaryAddress* and *mail* attributes.

Other Attributes:  
This multi-select box allows you to select other attributes for the comparison. The list is generated automatically from the user object attributes in your LDAP server.

Edit LDAP Query:  
Clicking on this text toggles the filter mode and you can enter the raw LDAP filter directly.

The **%uid** placeholder is replaced with the login name entered by the user upon login.

Examples:

- only username:

      (&(objectClass=inetOrgPerson)(memberOf=cn=nextcloudusers,ou=groups,
      dc=example,dc=com)(uid=%uid)

- username or email address:

      ((&(objectClass=inetOrgPerson)(memberOf=cn=nextcloudusers,ou=groups,
      dc=example,dc=com)(|(uid=%uid)(mail=%uid)))

## Source 5: admin_manual/configuration_user/user_auth_ldap_api.md > The LDAP configuration API > Configuration keys

Section: The LDAP configuration API > Configuration keys

Filter used to retrieve user | | ldapUserFilterMode | rw | no | used by the Settings Wizard, set to 1 for manual editing | | ldapAttributesForUserSearch | rw | no | attributes to be matched when searching for users.

separate by ; |
| ldapGroupFilter | rw | no | LDAP Filter used to retrieve groups |
| ldapGroupFilterMode | rw | no | used by the Settings Wizard, set to 1 for manual editing |
| ldapGroupFilterObjectclass | rw | no | set by the Settings Wizard (web UI) |
| ldapGroupFilterGroups | rw | no | set by the Settings Wizard (web UI) |
| ldapGroupMemberAssocAttr | rw | no | attribute that indicates group members, one of: member, memberUid, uniqueMember, gidNumber |
| ldapGroupDisplayName | rw | no | Attribute used as display name for groups, required if groups are used |
| ldapAttributesForGroupSearch | rw | no | attributes to be matched when searching for groups.

separate by ; |
| ldapLoginFilter | rw | yes | LDAP Filter used to authenticate users |
| ldapLoginFilterMode | rw | no | used by the Settings Wizard, set to 1 for manual editing |
| ldapLoginFilterEmail | rw | no | set by the Settings Wizard (web UI) |
| ldapLoginFilterUsername | rw | no | set by the Settings Wizard (web UI) |
| ldapLoginFilterAttributes | rw | no | set by the Settings Wizard (web UI) |
| ldapQuotaAttribute | rw | no | LDAP attribute containing the quote value (per user) |
| ldapQuotaDefault | rw | no | Default Quota, if specified quota attribute is empty |
| ldapEmailAttribute | rw | no | LDAP attribute containing the email address (takes first if multiple are stored) |
| ldapCacheTTL | rw | no | How long results from LDAP are cached, defaults to 10min |
| ldapUuidUserAttribute | r | no | set in runtime |
| ldapUuidGroupAttribute | r | no | set in runtime |
| ldapConfigurationActive | rw | no | whether this configuration is active.

1 is on, 0 is off.

## Source 6: admin_manual/configuration_user/user_auth_ldap_api.md > The LDAP configuration API > Configuration keys

Section: The LDAP configuration API > Configuration keys

| Key | Mode | Required | Description |
|----|----|----|----|
| ldapHost | rw | yes | LDAP server host, supports protocol |
| ldapPort | rw | yes | LDAP server port |
| ldapBackupHost | rw | no | LDAP replica host |
| ldapBackupPort | rw | no | LDAP replica port |
| ldapOverrideMainServer | rw | no | Whether replica should be used instead |
| ldapBase | rw | yes | Base |
| ldapBaseUsers | rw | no | Base for users, defaults to general base if not specified |
| ldapBaseGroups | rw | no | Base for groups, defaults to general base if not specified |
| ldapAgentName | rw | no | DN for the (service) user to connect to LDAP |
| ldapAgentPassword | rw | no | Password for the service user |
| ldapTLS | rw | no | Whether to use StartTLS |
| turnOffCertCheck | rw | no | Turns off certificate validation for TLS connections |
| ldapIgnoreNamingRules | rw | no | Backwards compatibility, do not set it.

|
| ldapUserDisplayName | rw | yes | Attribute used as display name for users |
| ldapUserDisplayName2 | rw | no | Additional attribute, if set show on brackets next to the main attribute |
| ldapUserAvatarRule | rw | no | Specify the avatar integration behavior, possible values: "default", "none", "<data:$ATTRIBUTENAME>" |
| ldapGidNumber | rw | no | group ID attribute, needed for primary groups on OpenLDAP (and compatible) |
| ldapUserFilterObjectclass | rw | no | set by the Settings Wizard (web UI) |
| ldapUserFilterGroups | rw | no | set by the Settings Wizard (web UI) |
| ldapUserFilter | rw | yes | LDAP Filter used to retrieve user |
| ldapUserFilterMode | rw | no | used by the Settings Wizard, set to 1 for manual editing |
| ldapAttributesForUserSearch | rw | no | attributes to be matched when searching for users.

## Source 7: admin_manual/configuration_user/user_auth_ldap_api.md > The LDAP configuration API > Creating a configuration > Example

Section: The LDAP configuration API > Creating a configuration > Example

$ curl -X POST https://admin:secret@example.com/ocs/v2.php/apps/user_ldap/api/v1/config -H "OCS-APIREQUEST: true"

- Creates a new, empty configuration

## Source 8: admin_manual/configuration_user/user_auth_ldap_api.md > The LDAP configuration API > Deleting a configuration > Example

Section: The LDAP configuration API > Deleting a configuration > Example

$ curl -X DELETE ``https://admin:secret@example.com/ocs/v2.php/apps/user_ldap/api/v1/config/s02 -H "OCS-APIREQUEST: true"

- deletes the LDAP configuration

## Source 9: admin_manual/configuration_user/user_auth_ldap_api.md > The LDAP configuration API > Modifying a configuration > Example

Section: The LDAP configuration API > Modifying a configuration > Example

$ curl -X PUT https://admin:secret@example.com/ocs/v2.php/apps/user_ldap/api/v1/config/s01 -H "OCS-APIREQUEST: true" -d "configData[ldapHost]=ldap%3A%2F%2Fldap.server.tld &configData[ldapPort]=389"

- updates the LDAP configuration

## Source 10: admin_manual/configuration_user/user_auth_ldap_api.md > The LDAP configuration API > Reading a configuration > Example

Section: The LDAP configuration API > Reading a configuration > Example

$ curl -X GET https://admin:secret@example.com/ocs/v2.php/apps/user_ldap/api/v1/config/s02?showPassword=1 -H "OCS-APIREQUEST: true"

- fetches the LDAP configuration

## Source 11: admin_manual/configuration_user/user_auth_ldap_api.md > The LDAP configuration API > Reading a configuration > XML output

Section: The LDAP configuration API > Reading a configuration > XML output

``` xml <?xml version="1.0"?> <ocs> <meta> <status>ok</status> <statuscode>200</statuscode> <message>OK</message> </meta> <data> <ldapHost>ldap://ldap.server.tld</ldapHost> <ldapPort>389</ldapPort> <ldapBackupHost></ldapBackupHost> <ldapBackupPort></ldapBackupPort> <ldapBase>ou=Department XLII,dc=example,dc=com</ldapBase> <ldapBaseUsers>ou=users,ou=Department XLII,dc=example,dc=com</ldapBaseUsers> <ldapBaseGroups>ou=Department XLII,dc=example,dc=com</ldapBaseGroups> <ldapAgentName>cn=root,dc=example,dc=com</ldapAgentName> <ldapAgentPassword>Secret</ldapAgentPassword> <ldapTLS>1</ldapTLS> <turnOffCertCheck>0</turnOffCertCheck> <ldapIgnoreNamingRules/> <ldapUserDisplayName>displayname</ldapUserDisplayName> <ldapUserDisplayName2>uid</ldapUserDisplayName2> <ldapGidNumber>gidNumber</ldapGidNumber> <ldapUserFilterObjectclass>inetOrgPerson</ldapUserFilterObjectclass> <ldapUserFilterGroups></ldapUserFilterGroups> <ldapUserFilter>(&amp;(objectclass=nextcloudUser)(nextcloudEnabled=TRUE))</ldapUserFilter> <ldapUserFilterMode>1</ldapUserFilterMode> <ldapGroupFilter>(&amp;(|(objectclass=nextcloudGroup)))</ldapGroupFilter> <ldapGroupFilterMode>0</ldapGroupFilterMode> <ldapGroupFilterObjectclass>nextcloudGroup</ldapGroupFilterObjectclass> <ldapGroupFilterGroups></ldapGroupFilterGroups> <ldapGroupMemberAssocAttr>memberUid</ldapGroupMemberAssocAttr> <ldapGroupDisplayName>cn</ldapGroupDisplayName> <ldapLoginFilter>(&amp;(|(objectclass=inetOrgPerson))(uid=%uid))</ldapLoginFilter> <ldapLoginFilterMode>0</ldapLoginFilterMode> <ldapLoginFilterEmail>0</ldapLoginFilterEmail> <ldapLoginFilterUsername>1</ldapLoginFilterUsername> <ldapLoginFilterAttributes></ldapLoginFilterAttributes> <ldapQuotaAttribute></ldapQuotaAttribute> <ldapQuotaDefault>20 MB</ldapQuotaDefault> <ldapEmailAttribute>mail</ldapEmailAttribute> <ldapCacheTTL>600</ldapCacheTTL> <ldapUuidUserAttribute>auto</ldapUuidUserAttribute> <ldapUuidGroupAttribute>auto</ldapUuidGroupAttribute> <ldapOverrideMainServer></ldapOverrideMainServer> <ldapConfigurationActive>1</ldapConfigurationActive> <ldapAttributesForUserSearch>uid;sn;givenname</ldapAttributesForUserSearch> <ldapAttributesForGroupSearch></ldapAttributesForGroupSearch> <ldapExperiencedAdmin>0</ldapExperiencedAdmin> <homeFolderNamingRule>attr:mail</homeFolderNamingRule> <hasPagedResultSupport></hasPagedResultSupport> <hasMemberOfFilterSupport>1</hasMemberOfFilterSupport> <useMemberOfToDetectMembership>1</useMemberOfToDetectMembership> <ldapExpertUsernameAttr></ldapExpertUsernameAttr> <ldapExpertUUIDUserAttr></ldapExpertUUIDUserAttr> <ldapExpertUUIDGroupAttr></ldapExpertUUIDGroupAttr> <lastJpegPhotoLookup>0</lastJpegPhotoLookup> <ldapNestedGroups>0</ldapNestedGroups> <ldapPagingSize>500</ldapPagingSize> <turnOnPasswordChange>1</turnOnPasswordChange> <ldapDynamicGroupMemberURL></ldapDynamicGroupMemberURL> <ldapDefaultPPolicyDN></ldapDefaultPPolicyDN> </data> </ocs> ```

## Source 12: occ_command.md > Using the occ command > LDAP commands > ldap:test-user-settings

Section: Using the occ command > LDAP commands > ldap:test-user-settings

Tests user-related LDAP settings:

    sudo -E -u www-data php occ ldap:test-user-settings "cn=philip j. fry,ou=people,dc=planetexpress,dc=com" --group "Everyone"

    User cn=philip j. fry,ou=people,dc=planetexpress,dc=com is mapped with account name fry.
    Known UUID is ce6cd914-71d5-103f-95a8-ad2dab17b2f9.
    Configuration prefix is s01

    Attributes set in configuration:
    - ldapExpertUsernameAttr: uid
    - ldapUuidUserAttribute: auto
    - ldapEmailAttribute: mail
    - ldapUserDisplayName: cn

    Attributes fetched from LDAP using filter (|(objectclass=inetOrgPerson)):
    - entryuuid: ["ce6cd914-71d5-103f-95a8-ad2dab17b2f9"]
    - uid: ["fry"]
    - mail: ["fry@planetexpress.com"]
    - cn: ["Philip J. Fry"]

    Detected UUID attribute: entryuuid

    UUID for cn=philip j. fry,ou=people,dc=planetexpress,dc=com: ce6cd914-71d5-103f-95a8-ad2dab17b2f9

    Group information:
    Configuration:
    - ldapGroupFilter: (|(objectclass=groupOfNames))
    - ldapGroupMemberAssocAttr: member

    Primary group:
    Group from gidNumber:
    All known groups: ["Ship crew", "Everyone"]
    MemberOf usage: off (0,1)

    Group Everyone:
    Group cn=everyone,ou=groups,dc=planetexpress,dc=com is mapped with name Everyone.
    Known UUID is ce8b61c2-71d5-103f-95af-ad2dab17b2f9.
    Members: ["bender", "fry", "leela"]

## Source 13: user_auth_ldap.md > User authentication with LDAP > Additional configuration options via occ > Administrative Group mapping

Section: User authentication with LDAP > Additional configuration options via occ > Administrative Group mapping

It is possible to promote **one** LDAP per connection as an admin group, so that all its members also have administrative privileges in Nextcloud.

A group can either be promoted via a dedicated `occ` call providing a group parameter that can be either a nextcloud group ID or a group name that will be search against. When a search is executed an exact match is required.

Example usage:

$ sudo -E -u www-data php occ ldap:promote-group --help
    Description:
      declares the specified group as admin group (only one is possible per LDAP configuration)

Usage:
      ldap:promote-group [options] [--] <group>

Arguments:
      group                 the group ID in Nextcloud or a group name

Options:
      -y, --yes             do not ask for confirmation
    …

# Example
    $ sudo -E -u www-data php occ ldap:promote-group  "Nextcloud Admins"
    Promote Nextcloud Admins to the admin group (y|N)? y
    Group Nextcloud Admins was promoted

$ sudo -E -u www-data php occ ldap:promote-group  "Paramount Court"
    Promote Nextcloud Admins to the admin group and demote Nextcloud Admins (Group ID: nextcloud_admins) (y|N)? y
    Group Paramount Court was promoted

$ sudo -E -u www-data php occ ldap:promote-group  "Paramount Court"
    The specified group is already promoted

> [!NOTE]
> Note the group ID will only be displayed when it differs from the group's display name.

It is also possible to set the admin group mapping using `occ ldap:set-config $configId ldapAdminGroup $groupId`, but as the Nextcloud group ID might not be known (yet) it is recommended (especially for automated setups) to use the <span class="title-ref">promote-group</span> command, that would also pull in the group and determine the group ID.

In order to demote or reset a promotion, an empty string should be set against to the targeted config's ldapAdminGroup:

# Reset an admin group mapping via set-config
    occ ldap:set-config $configId ldapAdminGroup ""
    # Example
    occ ldap:set-config s01 ldapAdminGroup ""

## Source 14: user_auth_ldap.md > User authentication with LDAP > Additional configuration options via occ > Administrative Group mapping

Section: User authentication with LDAP > Additional configuration options via occ > Administrative Group mapping

should be set against to the targeted config's ldapAdminGroup: # Reset an admin group mapping via set-config
    occ ldap:set-config $configId ldapAdminGroup ""
    # Example
    occ ldap:set-config s01 ldapAdminGroup ""

> [!TIP]
> To have more than one administrative groups in a connection, create a holding group in your LDAP directory that contains the single groups as nested members, and promote this one.

## Source 15: user_auth_ldap.md > User authentication with LDAP > Advanced settings > Directory settings

Section: User authentication with LDAP > Advanced settings > Directory settings

Base DN in the Basic setting. You can specify multiple base trees, one in each line. - Example: *cn=barcelona,dc=my-company,dc=com*\
  *cn=madrid,dc=my-company,dc=com*

Group Search Attributes:  
These attributes are used when a search for groups is done, for example in the share dialogue. By default the group display name attribute as specified above is used. Multiple attributes can be given, one in each line.

If you override the default, the group display name attribute will not be taken into account, unless you specify it as well.

- Example:

*cn*\
  *description*

Group Member association:  
The attribute that is used to indicate group memberships, i.e. the attribute used by LDAP groups to refer to their users.

Nextcloud detects the value automatically. You should only change it if you have a very valid reason and know what you are doing.

- Example: *uniquemember*

Nested groups:  
Enable group member retrieval from sub groups.

To allow user listing and login from nested groups, please see **User listing and login per nested groups** in the section **Troubleshooting, Tips and Tricks**.

Enable LDAP password changes per user:  
Allow LDAP users to change their password and allow Super Administrators and Group Administrators to change the password of their LDAP users.

To enable this feature, the following requirements have to be met:

- General requirements:

> - Access control policies must be configured on the LDAP server to grant permissions for password changes. The User DN as configured in *Server Settings* needs to have write permissions in order to update the userPassword attribute.
> - Passwords are sent in plaintext to the LDAP server. Therefore, transport encryption must be used for the communication between Nextcloud and the LDAP server, e.g. employ LDAPS.
> - Enabling password hashing on the LDAP server is highly recommended. While Active Directory stores passwords in a one-way format by default, OpenLDAP users could configure the `ppolicy_hash_cleartext` directive of the ppolicy overlay that ships with OpenLDAP.

- Additional requirements for Active Directory:

## Source 16: user_auth_ldap_api.md > The LDAP configuration API > Configuration keys

Section: The LDAP configuration API > Configuration keys

Filter used to retrieve user | | ldapUserFilterMode | rw | no | used by the Settings Wizard, set to 1 for manual editing | | ldapAttributesForUserSearch | rw | no | attributes to be matched when searching for users.

separate by ; |
| ldapGroupFilter | rw | no | LDAP Filter used to retrieve groups |
| ldapGroupFilterMode | rw | no | used by the Settings Wizard, set to 1 for manual editing |
| ldapGroupFilterObjectclass | rw | no | set by the Settings Wizard (web UI) |
| ldapGroupFilterGroups | rw | no | set by the Settings Wizard (web UI) |
| ldapGroupMemberAssocAttr | rw | no | attribute that indicates group members, one of: member, memberUid, uniqueMember, gidNumber |
| ldapGroupDisplayName | rw | no | Attribute used as display name for groups, required if groups are used |
| ldapAttributesForGroupSearch | rw | no | attributes to be matched when searching for groups.

separate by ; |
| ldapLoginFilter | rw | yes | LDAP Filter used to authenticate users |
| ldapLoginFilterMode | rw | no | used by the Settings Wizard, set to 1 for manual editing |
| ldapLoginFilterEmail | rw | no | set by the Settings Wizard (web UI) |
| ldapLoginFilterUsername | rw | no | set by the Settings Wizard (web UI) |
| ldapLoginFilterAttributes | rw | no | set by the Settings Wizard (web UI) |
| ldapQuotaAttribute | rw | no | LDAP attribute containing the quote value (per user) |
| ldapQuotaDefault | rw | no | Default Quota, if specified quota attribute is empty |
| ldapEmailAttribute | rw | no | LDAP attribute containing the email address (takes first if multiple are stored) |
| ldapCacheTTL | rw | no | How long results from LDAP are cached, defaults to 10min |
| ldapUuidUserAttribute | r | no | set in runtime |
| ldapUuidGroupAttribute | r | no | set in runtime |
| ldapConfigurationActive | rw | no | whether this configuration is active.

1 is on, 0 is off.

## Source 17: workflowengine-workflowengine.js:1 > workflowengine-workflowengine.js:1

### code search hit (pattern: 'group.*admin.*for')
File: dist/workflowengine-workflowengine.js:1
```
(()=>{var M,z,b,p={2895(M,z){function b(M){return"function"==typeof M.value||(console.warn("[Vue-click-outside:] provided expression",M.expression,"is not a function."),!1)}function p(M){return void 0!==M.componentInstance&&M.componentInstance.$isServer}M.exports={bind:function(M,z,O){if(!b(z))return;function A(z){if(O.context){var b=z.path||z.composedPath&&z.composedPath();b&&b.length>0&&b.unshift(z.target),M.contains(z.target)||function(M,z){if(!M||!z)return!1;for(var b=0,p=z.length;b<p;b++)try{if(M.contains(z[b]))return!0;if(z[b].contains(M))return!1}catch(M){return!1}return!1}(O.context.po
```

## Source 18: zxcvbn.js:17 > zxcvbn.js:17

### code search hit (pattern: 'group.*admin.*for')
File: core/vendor/zxcvbn/dist/zxcvbn.js:17
```
passwords: "123456,password,12345678,qwerty,123456789,12345,1234,111111,1234567,dragon,123123,baseball,abc123,football,monkey,letmein,shadow,master,696969,mustang,666666,qwertyuiop,123321,1234567890,pussy,superman,654321,1qaz2wsx,7777777,fuckyou,qazwsx,jordan,123qwe,000000,killer,trustno1,hunter,harley,zxcvbnm,asdfgh,buster,batman,soccer,tigger,charlie,sunshine,iloveyou,fuckme,ranger,hockey,computer,starwars,asshole,pepper,klaster,112233,zxcvbn,freedom,princess,maggie,pass,ginger,11111111,131313,fuck,love,cheese,159753,summer,chelsea,dallas,biteme,matrix,yankees,6969,corvette,austin,access,thu
```

## Source 19: zxcvbn.js:18 > zxcvbn.js:18

### code search hit (pattern: 'group.*admin.*for')
File: core/vendor/zxcvbn/dist/zxcvbn.js:18
```
english_wikipedia: "the,of,and,in,was,is,for,as,on,with,by,he,at,from,his,an,were,are,which,doc,https,also,or,has,had,first,one,their,its,after,new,who,they,two,her,she,been,other,when,time,during,there,into,school,more,may,years,over,only,year,most,would,world,city,some,where,between,later,three,state,such,then,national,used,made,known,under,many,university,united,while,part,season,team,these,american,than,film,second,born,south,became,states,war,through,being,including,both,before,north,high,however,people,family,early,history,album,area,them,series,against,until,since,district,county,name,w
```

## Source 20: zxcvbn.js:18 > zxcvbn.js:18

### code search hit (pattern: 'manager.*attribute')
File: core/vendor/zxcvbn/dist/zxcvbn.js:18
```
english_wikipedia: "the,of,and,in,was,is,for,as,on,with,by,he,at,from,his,an,were,are,which,doc,https,also,or,has,had,first,one,their,its,after,new,who,they,two,her,she,been,other,when,time,during,there,into,school,more,may,years,over,only,year,most,would,world,city,some,where,between,later,three,state,such,then,national,used,made,known,under,many,university,united,while,part,season,team,these,american,than,film,second,born,south,became,states,war,through,being,including,both,before,north,high,however,people,family,early,history,album,area,them,series,against,until,since,district,county,name,w
```
