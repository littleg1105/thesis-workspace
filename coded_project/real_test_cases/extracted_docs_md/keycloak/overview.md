\<#import "/templates/guide.adoc" as tmpl\> \<#import
"/templates/links.adoc" as links\>

\<@tmpl.guide title="Planning for securing applications and services"
priority=10 summary="Understand basic concepts for securing
applications."\>

As an OAuth2, OpenID Connect and SAML compliant server, {project_name}
can secure any application and service as long as the technology stack
they are using supports any of these protocols. For more details about
the security protocols supported by {project_name}, consider looking at
[{adminguide_name}]({adminguide_link}#sso-protocols).

Most of the support for some of these protocols is already available
from the programming language, framework, or reverse proxy they are
using. Leveraging the support already available from the application
ecosystem is a key aspect to make your application fully compliant with
security standards and best practices, so that you avoid vendor lock-in.

For some programming languages, {project_name} provides libraries that
try to fill the gap for the lack of support of a particular security
protocol or to provide a more rich and tightly coupled integration with
the server. These libraries are known by **Keycloak Client Adapters**,
and they should be used as a last resort if you cannot rely on what is
available from the application ecosystem.

<div class="included"
path="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/extracted_docs/keycloak/securing-apps/partials/overview/basic-steps.adoc">

# Basic steps to secure applications and services

These are the basic steps for securing an application or a service in
{project_name}.

1.  Register a client to a realm using one of these options:

- The {project_name} Admin Console

<!-- -->

- The client registration service

<!-- -->

- The CLI

1.  Enable OpenID Connect or SAML protocols in your application using
    one these options:

- Leveraging existing OpenID Connect and SAML support from the
  application ecosystem

- Using a {project_name} Adapter

This guide provides the detailed instructions for these steps. You can
find more details in the [Server Administration
Guide]({adminguide_link}) about how to register a client to
{project_name} through the administration console.

</div>

\<#include "partials/overview/getting-started.adoc" /\>
include::partials/overview/terminology.adoc\[\]

\</@tmpl.guide\>
