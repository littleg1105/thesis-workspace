\<#import "/templates/guide.adoc" as tmpl\> \<#import
"/templates/links.adoc" as links\>

\<@tmpl.guide title="{project_name} SAML Galleon feature pack for
WildFly and EAP" priority=60 summary="Using {project_name} SAML Galleon
feature pack to secure applications in WildFly and EAP."\>

The SAML adapter is distributed as a Galleon feature pack for wildfly 29
or newer. More details about the subject in the [WildFly
documentation](https://docs.wildfly.org/32/WildFly_Elytron_Security.html#Keycloak_SAML_Integration).
The same option is provided for [JBoss EAP 8
GA](https://docs.redhat.com/en/documentation/red_hat_jboss_enterprise_application_platform/8.0/html-single/using_single_sign-on_with_jboss_eap/index#securing-applications-with-saml_securing-applications-deployed-on-server-with-single-sign-on).

For an example about how to integrate Keycloak with JakartaEE
applications running on latest Wildfly/EAP, take a look at the
`servlet-saml-service-provider` Jakarta folder in the [Keycloak
Quickstart GitHub
Repository](https://github.com/keycloak/keycloak-quickstarts).

<div class="included"
path="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/extracted_docs/keycloak/securing-apps/partials/saml/installation.adoc">

# Installation

The provision of the feature pack is done using the
[wildfly-maven-plugin](https://docs.wildfly.org/wildfly-maven-plugin),
[wildfly-jar-maven-plugin](https://docs.wildfly.org/bootablejar/) or
[eap-maven-plugin](https://docs.redhat.com/en/documentation/red_hat_jboss_enterprise_application_platform/8.0/html/using_jboss_eap_on_openshift_container_platform/assembly_provisioning-a-jboss-eap-server-using-the-maven-plugin_default)
respectively.

## Example of provision using wildfly maven plugin

``` xml
<plugin>
    <groupId>org.wildfly.plugins</groupId>
    <artifactId>wildfly-maven-plugin</artifactId>
    <version>5.0.0.Final</version>
    <configuration>
        <feature-packs>
            <feature-pack>
                <location>wildfly@maven(org.jboss.universe:community-universe)#32.0.1.Final</location>
            </feature-pack>
            <feature-pack>
                <groupId>org.keycloak</groupId>
                <artifactId>keycloak-saml-adapter-galleon-pack</artifactId>
                <version>{version}</version>
            </feature-pack>
        </feature-packs>
        <layers>
            <layer>core-server</layer>
            <layer>web-server</layer>
            <layer>jaxrs-server</layer>
            <layer>datasources-web-server</layer>
            <layer>webservices</layer>
            <layer>keycloak-saml</layer>
            <layer>keycloak-client-saml</layer>
            <layer>keycloak-client-saml-ejb</layer>
        </layers>
    </configuration>
    <executions>
        <execution>
            <goals>
                <goal>package</goal>
            </goals>
        </execution>
    </executions>
</plugin>
```

## Example of provision using wildfly jar maven plugin

``` xml
<plugin>
    <groupId>org.wildfly.plugins</groupId>
    <artifactId>wildfly-jar-maven-plugin</artifactId>
    <version>11.0.2.Final</version>
    <configuration>
        <feature-packs>
            <feature-pack>
                <location>wildfly@maven(org.jboss.universe:community-universe)#32.0.1.Final</location>
            </feature-pack>
            <feature-pack>
                <groupId>org.keycloak</groupId>
                <artifactId>keycloak-saml-adapter-galleon-pack</artifactId>
                <version>{version}</version>
            </feature-pack>
        </feature-packs>
        <layers>
            <layer>core-server</layer>
            <layer>web-server</layer>
            <layer>jaxrs-server</layer>
            <layer>datasources-web-server</layer>
            <layer>webservices</layer>
            <layer>keycloak-saml</layer>
            <layer>keycloak-client-saml</layer>
            <layer>keycloak-client-saml-ejb</layer>
        </layers>
    </configuration>
    <executions>
        <execution>
            <goals>
                <goal>package</goal>
            </goals>
        </execution>
    </executions>
</plugin>
```

## Example of provision using EAP maven plugin

``` xml
<plugin>
    <groupId>org.jboss.eap.plugins</groupId>
    <artifactId>eap-maven-plugin</artifactId>
    <version>1.0.0.Final-redhat-00014</version>
    <configuration>
        <channels>
            <channel>
                <manifest>
                    <groupId>org.jboss.eap.channels</groupId>
                    <artifactId>eap-8.0</artifactId>
                </manifest>
            </channel>
        </channels>
        <feature-packs>
            <feature-pack>
                <location>org.keycloak:keycloak-saml-adapter-galleon-pack</location>
            </feature-pack>
        </feature-packs>
        <layers>
            <layer>core-server</layer>
            <layer>web-server</layer>
            <layer>jaxrs-server</layer>
            <layer>datasources-web-server</layer>
            <layer>webservices</layer>
            <layer>keycloak-saml</layer>
            <layer>keycloak-client-saml</layer>
            <layer>keycloak-client-saml-ejb</layer>
        </layers>
    </configuration>
    <executions>
        <execution>
            <goals>
                <goal>package</goal>
            </goals>
        </execution>
    </executions>
</plugin>
```

</div>

\<#include "partials/saml/general-config.adoc" /\>
include::partials/saml/idp-registration.adoc\[\]
include::partials/saml/logout.adoc\[\]
include::partials/saml/assertion-api.adoc\[\]
include::partials/saml/error_handling.adoc\[\]
include::partials/saml/debugging.adoc\[\]
include::partials/saml/multi-tenancy.adoc\[\]
include::partials/saml/saml-errors.adoc\[\]

\</@tmpl.guide\>
