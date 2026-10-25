<div class="included"
path="/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/repos/keycloak/docs/guides/server/../attributes.adoc">

</div>

\<#list ctx.guides as guide\> :links_server\_\${guide.id}\_name:
\${guide.title} :links_server\_\${guide.id}\_url: \#\${guide.id}
\</#list\>

\<#list ctx.guides as guide\>
include::\${guide.template}\[leveloffset=+\${guide.levelOffset}\]
\</#list\>
