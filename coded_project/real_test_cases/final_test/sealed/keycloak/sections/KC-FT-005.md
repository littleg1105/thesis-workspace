Source file: server-db.md
Section: Configure multiple datasources > Backward compatibility for the `quarkus.properties`

Section: Configure multiple datasources > Backward compatibility for the `quarkus.properties`

In the past, we instructed users to use raw Quarkus properties to
configure additional datasources in some places. However, as using
Quarkus properties in the `conf/quarkus.properties` file is considered
**unsupported**, it is strongly recommended to use the dedicated
additional datasources options as described above.

Before you are able to migrate to the dedicated options, you can still
specify the datasource settings via the Quarkus properties as follows:

``` properties
quarkus.datasource.user-store.db-kind=h2
quarkus.datasource.user-store.username=sa
quarkus.datasource.user-store.jdbc.url=jdbc:h2:mem:user-store;DB_CLOSE_DELAY=-1
quarkus.datasource.user-store.jdbc.transactions=xa
```

> [!WARNING]
> Use Quarkus properties **without quotation** for the datasource name,
> as properties with the quoted datasource name clash with the new
> datasource options mapping. Therefore, use
> `quarkus.datasource.user-store.db-kind=h2`, instead of
> `quarkus.datasource."user-store".db-kind=h2` to prevent any issues.

\<@opts.printRelevantOptions includedOptions="db db-\*
transaction-xa-enabled" excludedOptions="db-\*-\<datasource\>"\>
