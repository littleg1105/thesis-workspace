Source file: mod-auth-mellon.md
Section: Configuring mod_auth_mellon with {project_name} > Adding the Mellon Service Provider to the {project_name} Identity Provider > Editing the Mellon SP client

Section: Configuring mod_auth_mellon with {project_name} > Adding the Mellon Service Provider to the {project_name} Identity Provider > Editing the Mellon SP client

Use this procedure to set important client configuration parameters.

<div>

<div class="title">

Procedure

</div>

1.  Ensure **Force POST Binding** is On.

2.  Add paosResponse to the **Valid Redirect URIs** list:

3.  Copy the postResponse URL in **Valid Redirect URIs** and paste it
    into the empty add text fields just below the "+".

4.  Change `postResponse` to paosResponse\`. (The paosResponse URL is
    needed for SAML ECP.)

5.  Click **Save** at the bottom.

</div>

Many SAML SPs determine authorization based on a user’s membership in a
group. The {project_name} IdP can manage user group information but it
does not supply the user’s groups unless the IdP is configured to supply
it as a SAML attribute.

Perform the following procedure to configure the IdP to supply the
user’s groups as a SAML attribute.

<div>

<div class="title">

Procedure

</div>

1.  Click the **Client scopes** tab of the client.

2.  Click the dedicated scope placed in the first row.

3.  In the Mappers page, click the **Add mapper** button and select **By
    configuration**.

4.  From the Mapper Type list select **Group list**.

5.  Set Name to `group` `list`.

6.  Set the SAML attribute name to `groups`.

7.  Click **Save**.

</div>

The remaining steps are performed on \$sp_host.
