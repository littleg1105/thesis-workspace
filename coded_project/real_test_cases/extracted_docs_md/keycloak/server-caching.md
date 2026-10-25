\<#import "/templates/guide.adoc" as tmpl\> \<#import
"/templates/kc.adoc" as kc\> \<#import "/templates/options.adoc" as
opts\> \<#import "/templates/links.adoc" as links\>

\<@tmpl.guide title="Configuring distributed caches" summary="Configure
the caching layer to cluster multiple {project_name} instances and to
increase performance."\>

{project_name} is designed for high availability and multi-node
clustered setups. The current distributed cache implementation is built
on top of [Infinispan](https://infinispan.org), a high-performance,
distributable in-memory data grid.

# Enable distributed caching

When you start {project_name} in production mode, by using the `start`
command, caching is enabled and all {project_name} nodes in your network
are discovered.

By default, caches use the `jdbc-ping` stack which is based upon a TCP
transport and uses the configured database to track nodes joining the
cluster. {project_name} allows you to either choose from a set of
pre-defined default transport stacks, or to define your own custom
stack, as you will see later in this {section}.

To explicitly enable distributed infinispan caching, enter this command:

\<@kc.start parameters="--cache=ispn"/\>

When you start {project_name} in development mode, by using the
`start-dev` command, {project_name} uses only local caches and
distributed caches are completely disabled by implicitly setting the
`--cache=local` option. The `local` cache mode is intended only for
development and testing purposes.

# Configuring caches

{project_name} provides a regular
{infinispan_configuring_docs}\[Infinispan configuration file\] located
at `conf/cache-ispn.xml`. This file contains the default configuration
used for the cache-container and JGroups transport.

The following table gives an overview of the specific caches
{project_name} uses:

<table>
<thead>
<tr>
<th><p>Cache nam</p></th>
<th><p><em>Cache Typ</em></p></th>
<th><p><em>Description</em></p></th>
</tr>
</thead>
<tbody>
<tr>
<td><p>realm</p></td>
<td><p><strong>Loca</strong></p></td>
<td><pre><code>Cache persisted realm data
</code></pre></td>
</tr>
<tr>
<td><p>user</p></td>
<td><p><strong>Loca</strong></p></td>
<td><pre><code>Cache persisted user data
</code></pre></td>
</tr>
<tr>
<td><p>authorization</p></td>
<td><p>Loca</p></td>
<td><pre><code>Cache persisted authorization data
</code></pre></td>
</tr>
<tr>
<td><p>key</p></td>
<td><p><strong>Loca</strong></p></td>
<td><pre><code>Cache external public keys
</code></pre></td>
</tr>
<tr>
<td><p>cr</p></td>
<td><pre><code>Loca</code></pre></td>
<td><pre><code>Cache for X.509 authenticator CRLs
</code></pre></td>
</tr>
<tr>
<td><p>work</p></td>
<td><p>Replicate</p></td>
<td><p>Propagate invalidation messages across nodes</p></td>
</tr>
<tr>
<td><p>authenticationSession</p></td>
<td><p><strong>Distribute</strong></p></td>
<td><p>Caches authentication sessions, created/destroyed/expired during
the authentication process</p></td>
</tr>
<tr>
<td><p>session</p></td>
<td><p><strong>Distribute</strong></p></td>
<td><p>Cache persisted user session data</p></td>
</tr>
<tr>
<td><p>clientSession</p></td>
<td><p><strong>Distribute</strong></p></td>
<td><p>Cache persisted client session data</p></td>
</tr>
<tr>
<td><p>offlineSession</p></td>
<td><p><strong>Distribute</strong></p></td>
<td><p>Cache persisted offline user session data</p></td>
</tr>
<tr>
<td><p>offlineClientSession</p></td>
<td><p><strong>Distribute</strong></p></td>
<td><p>Cache persisted offline client session data</p></td>
</tr>
<tr>
<td><p>loginFailure</p></td>
<td><p><strong>Distribute</strong></p></td>
<td><p>keep track of failed logins, fraud detection</p></td>
</tr>
</tbody><tfoot>
<tr>
<td><p>actionToken</p></td>
<td><p><strong>Distribute</strong></p></td>
<td><p>Caches action Tokens</p></td>
</tr>
</tfoot>
&#10;</table>

## Cache types and defaults

<div>

<div class="title">

Local caches

</div>

{project_name} caches persistent data locally to avoid unnecessary
round-trips to the database.

</div>

The following data is kept local to each node in the cluster using local
caches:

- **realms** and related data like clients, roles, and groups.

- **users** and related data like granted roles and group memberships.

- **authorization** and related data like resources, permissions, and
  policies.

- **keys**

Local caches for realms, users, and authorization are configured to hold
up to 10,000 entries per default. The local key cache can hold up to
1,000 entries per default and defaults to expire every one hour.
Therefore, keys are forced to be periodically downloaded from external
clients or identity providers.

In order to achieve an optimal runtime and avoid additional round-trips
to the database you should consider looking at the configuration for
each cache to make sure the maximum number of entries is aligned with
the size of your database. More entries you can cache, less often the
server needs to fetch data from the database. You should evaluate the
trade-offs between memory utilization and performance.

<div>

<div class="title">

Invalidation of local caches

</div>

Local caching improves performance, but adds a challenge in multi-node
setups.

</div>

When one {project_name} node updates data in the shared database, all
other nodes need to be aware of it, so they invalidate that data from
their caches.

The `work` cache is a replicated cache and used for sending these
invalidation messages. The entries/messages in this cache are very
short-lived, and you should not expect this cache growing in size over
time.

<div>

<div class="title">

Authentication sessions

</div>

Authentication sessions are created whenever a user tries to
authenticate. They are automatically destroyed once the authentication
process completes or due to reaching their expiration time.

</div>

The `authenticationSessions` distributed cache is used to store
authentication sessions and any other data associated with it during the
authentication process.

By relying on a distributable cache, authentication sessions are
available to any node in the cluster so that users can be redirected to
any node without losing their authentication state. However,
production-ready deployments should always consider session affinity and
favor redirecting users to the node where their sessions were initially
created. By doing that, you are going to avoid unnecessary state
transfer between nodes and improve CPU, memory, and network utilization.

<div>

<div class="title">

User sessions

</div>

Once the user is authenticated, a user session is created. The user
session tracks your active users and their state so that they can
seamlessly authenticate to any application without being asked for their
credentials again. For each application, the user authenticates with a
client session, so that the server can track the applications the user
is authenticated with and their state on a per-application basis.

</div>

User and client sessions are automatically destroyed whenever the user
performs a logout, the client performs a token revocation, or due to
reaching their expiration time.

The session data are stored in the database by default and loaded
on-demand to the following caches:

- `sessions`

- `clientSessions`

By relying on a distributable cache, cached user and client sessions are
available to any node in the cluster so that users can be redirected to
any node without the need to load session data from the database.
However, production-ready deployments should always consider session
affinity and favor redirecting users to the node where their sessions
were initially created. By doing that, you are going to avoid
unnecessary state transfer between nodes and improve CPU, memory, and
network utilization.

These in-memory caches for user sessions and client sessions are limited
to, by default, 10000 entries per node which reduces the overall memory
usage of {project_name} for larger installations. The internal caches
will run with only a single owner for each cache entry.

<div>

<div class="title">

Offline user sessions

</div>

As an OpenID Connect Provider, the server is capable of authenticating
users and issuing offline tokens. When issuing an offline token after
successful authentication, the server creates an offline user session
and offline client session.

</div>

The following caches are used to store offline sessions:

- offlineSessions

- offlineClientSessions

Like the user and client sessions caches, the offline user and client
session caches are limited to 10000 entries per node by default. Items
which are evicted from the memory will be loaded on-demand from the
database when needed.

<div>

<div class="title">

Password brute force detection

</div>

The `loginFailures` distributed cache is used to track data about failed
login attempts. This cache is needed for the Brute Force Protection
feature to work in a multi-node {project_name} setup.

</div>

<div>

<div class="title">

Action tokens

</div>

Action tokens are used for scenarios when a user needs to confirm an
action asynchronously, for example in the emails sent by the forgot
password flow. The `actionTokens` distributed cache is used to track
metadata about action tokens.

</div>

> [!TIP]
> You can see the applied Infinispan configuration in the logs by
> configuring
> `--log-level=info,org.keycloak.connections.infinispan.DefaultInfinispanConnectionProviderFactory:debug`.

## Volatile user sessions

By default, regular user sessions are stored in the database and loaded
on-demand to the cache. It is possible to configure {project_name} to
store regular user sessions in the cache only and minimize calls to the
database.

Since all the sessions in this setup are stored in-memory, there are two
side effects related to this:

- Losing sessions when all {project_name} nodes restart.

- Increased memory consumption.

When using volatile user sessions, the cache is the source of truth for
user and client sessions. {project_name} automatically adjusts the
number of entries that can be stored in memory, and increases the number
of copies to prevent data loss.

Follow these steps to enable this setup:

1.  Disable `persistent-user-sessions` feature using the following
    command:

        bin/kc.sh start --features-disabled=persistent-user-sessions ...

> [!NOTE]
> Disabling `persistent-user-sessions` is not possible when `multi-site`
> feature is enabled.

## Configuring cache maximum size

In order to reduce memory usage, it’s possible to place an upper bound
on the number of entries which are stored in a given cache. To specify
an upper bound of on a cache, you must provide the following command
line argument `--cache-embedded-${CACHE_NAME}-max-count=`, with
`${CACHE_NAME}` replaced with the name of the cache you would like to
apply the upper bound to. For example, to apply an upper-bound of `1000`
to the `offlineSessions` cache you would configure
`--cache-embedded-offline-sessions-max-count=1000`. An upper bound can
not be defined on the following caches: `actionToken`,
`authenticationSessions`, `loginFailures`, `work`.

Setting a maximum cache size for `sessions`, `clientSessions` is not
supported when volatile sessions are enabled.

## Specify your own cache configuration file

To specify your own cache configuration file, enter this command:

\<@kc.start parameters="--cache-config-file=my-cache-file.xml"/\>

The configuration file is relative to the `conf/` directory.

## Modifying cache configuration defaults

{project_name} automatically creates all required caches with the
expected configurations. You can add additional caches or override the
default cache configurations in `conf/cache-ispn.xml` or in your own
file provided via `--cache-config-file`.

To see the applied Infinispan configuration in the logs, configure
`--log-level=info,org.keycloak.connections.infinispan.DefaultInfinispanConnectionProviderFactory:debug`.

> [!WARNING]
> While overriding the default cache configurations via XML is
> technically possible, it is not supported. This is only recommended
> for advanced use-cases where the default cache configurations are
> proven to be problematic. The only supported way to change the default
> cache configurations is via the `cache-...` options.

In order to prevent a warning being logged when a modified default cache
configuration is detected, add the following option:

\<@kc.start parameters="--cache-config-mutate=true"/\>

## CLI options for remote server

For configuration of {project_name} server for high availability and
multi-node clustered setup there was introduced following CLI options
`cache-remote-host`, `cache-remote-port`, `cache-remote-username` and
`cache-remote-password` simplifying configuration within the XML file.
Once any of the declared CLI parameters are present, it is expected
there is no configuration related to remote store present in the XML
file.

### Connecting to an insecure Infinispan server

> [!WARNING]
> Disabling security is not recommended in production!

In a development or test environment, it is easier to start an unsecured
Infinispan server. For these use case, the CLI options
`cache-remote-tls-enabled` disables the encryption (TLS) between
{project_name} and {jdgserver_name}. {project_name} will fail to start
if the {jdgserver_name} server is configured to accept only encrypted
connections.

The CLI options `cache-remote-username` and `cache-remote-password` are
optional and, if not set, {project_name} will connect to the
{jdgserver_name} server without presenting any credentials. If the
{jdgserver_name} server has authentication enabled, {project_name} will
fail to start.

# Topology aware data distribution

Configuring {project_name} to be aware of your network topology,
increases data availability in the presence of hardware failures, as
Infinispan is able to ensure that data is distributed correctly. For
example, if `num_owners=2` is configured for a cache, it will ensure
that the two owners are not stored on the same node when possible.

> [!NOTE]
> By default, user and client sessions are safely stored in the
> database, and they are not affected by these settings. The remaining
> distributed caches are affected by this configuration.

The following topology information is available to configure:

Site name  
If your {project_name} cluster is deployed between different
datacenters, use this option to ensure the data replicas are stored in a
different datacenter. It prevents data loss if a datacenter goes offline
or fails.

Use the SPI option `spi-cache-embedded—​default—​site-name` (or
environment variable `KC_SPI_CACHE_EMBEDDED_`*`DEFAULT`*`_SITE_NAME`).
The value itself is not important, but each datacenter must have a
unique value.

For example: `--spi-cache-embedded—​default—​site-name=site-1`

Rack name  
If your {project_name} cluster is running in different racks on your
datacenter, set this option to ensure the data replicas are stored in a
different physical rack. It prevents data loss if a rack is suddenly
disconnected or fails.

Use the SPI option `spi-cache-embedded—​default—​rack-name` (or
environment variable `KC_SPI_CACHE_EMBEDDED_`*`DEFAULT`*`_RACK_NAME`).
The value itself is not important, but each rack must have a unique
value.

For example: `--spi-cache-embedded—​default—​rack-name=rack-1`

Machine name  
If you have multiple {project_name} instances running on the same
physical machine (using virtual machines or containers for example), use
this option to ensure the data replicas are stored in different physical
machines. It prevents data loss against a physical machine failure.

Use the SPI option `spi-cache-embedded—​default—​machine-name` (or
environment variable
`KC_SPI_CACHE_EMBEDDED_`*`DEFAULT`*`_MACHINE_NAME`). The value itself is
not important, but each machine must have a unique value.

For example: `--spi-cache-embedded—​default—​machine-name=machine-1`

> [!NOTE]
> The {project_name} Operator automatically configure the machine name
> based on the Kubernetes node. It ensures that if multiple pods are
> scheduled on the same node, data replicas are still replicated across
> distinct nodes when possible. We recommend to set up anti-affinity
> rules and/or topology spread constraints to prevent multiple Pods from
> being scheduled on the same node, further reducing the risk of a
> single node failure causing data loss.

# Transport stacks

Transport stacks ensure that {project_name} nodes in a cluster
communicate in a reliable fashion. {project_name} supports a wide range
of transport stacks:

\<@opts.expectedValues option="cache-stack"/\>

To apply a specific cache stack, enter this command:

\<@kc.start parameters="--cache-stack=\<stack\>"/\>

The default stack is set to `jdbc-ping` when distributed caches are
enabled, which is backwards compatible with the defaults in the 26.x
release stream of {project_name}.

## Available transport stacks

The following table shows transport stacks that are available without
any further configuration than using the `--cache-stack` runtime option:

<table>
<thead>
<tr>
<th><p>Stack nam</p></th>
<th><p><em>Transport protoco</em></p></th>
<th><pre><code>Discovery
</code></pre></th>
</tr>
</thead>
<tbody>
<tr>
<td><p><code>jdbc-ping</code></p></td>
<td><p>TCP</p></td>
<td><p>Database registry using the JGroups <code>JDBC_PING2</code>
protocol.</p></td>
</tr>
</tbody><tfoot>
<tr>
<td><p><code>jdbc-ping-udp</code> (deprecated)</p></td>
<td><p>UDP</p></td>
<td><p>Database registry using the JGroups <code>JDBC_PING2</code>
protocol.</p></td>
</tr>
</tfoot>
&#10;</table>

The following table shows transport stacks that are available using the
`--cache-stack` runtime option and a minimum configuration:

<table>
<thead>
<tr>
<th><p>Stack nam</p></th>
<th><p><em>Transport protoco</em></p></th>
<th><pre><code>Discovery
</code></pre></th>
</tr>
</thead>
<tbody>
<tr>
<td><p><code>kubernetes</code> (deprecated)</p></td>
<td><p>TCP</p></td>
<td><p>DNS resolution using the JGroups <code>DNS_PING</code> protocol.
It requires to set <code>jgroups.dns.query</code> to the headless
service FQDN.</p></td>
</tr>
<tr>
<td><p><code>tcp</code> (deprecated)</p></td>
<td><p>TCP</p></td>
<td><p>IP multicast using the JGroups <code>MPING</code> protocol. See
below on how to configure a unique <code>jgroups.mcast_addr</code> or
<code>jgroups.mcast_port</code> for each cluster.</p></td>
</tr>
</tbody><tfoot>
<tr>
<td><p><code>udp</code> (deprecated)</p></td>
<td><p>UDP</p></td>
<td><p>IP multicast using the JGroups <code>PING</code> protocol. See
below on how to configure a unique <code>jgroups.mcast_addr</code> or
<code>jgroups.mcast_port</code> for each cluster.</p></td>
</tr>
</tfoot>
&#10;</table>

When using the `tcp`, `udp` or `jdbc-ping-udp` stack, each cluster must
use a different multicast address and/or port so that their nodes form
distinct clusters. By default, {project_name} uses `239.6.7.8` as
multicast address for `jgroups.mcast_addr` and `46655` for the multicast
port `jgroups.mcast_port`.

> [!NOTE]
> Use `-D<property>=<value>` to pass the properties via the
> `JAVA_OPTS_APPEND` environment variable or in the CLI command.

<div class="example">

**Additional Stacks**

It is recommended to use one of the stacks available above. Additional
stacks are provided by Infinispan, but it is outside the scope of this
guide how to configure them. Please refer to
{infinispan_embedding_docs}#cluster-transport\[Setting up Infinispan
cluster transport\] and
{infinispan_embedding_docs}#customizing-jgroups-stacks_cluster-transport\[Customizing
JGroups stacks\] for further documentation.

</div>

# Securing transport stacks

Encryption using TLS is enabled by default for TCP-based transport
stacks, which is also the default configuration. No additional CLI
options or modifications of the cache XML are required as long as you
are using a TCP-based transport stack.

> [!NOTE]
> If you are using a transport stack based on `UDP` or `TCP_NIO2`,
> proceed as follows to configure the encryption of the transport stack:
>
> 1.  Set the option `cache-embedded-mtls-enabled` to `false`.
>
> 2.  Follow the documentation in [JGroups Encryption
>     documentation](http://jgroups.org/manual5/index.html#ENCRYPT) and
>     {infinispan_embedding_docs}#secure-cluster-transport\[Encrypting
>     cluster transport\].

With TLS enabled, {project_name} auto-generates a self-signed RSA 2048
bit certificate to secure the connection and uses TLS 1.3 to secure the
communication. The keys and the certificate are stored in the database
so they are available to all nodes. By default, the certificate is valid
for 60 days and is rotated at runtime every 30 days. Use the option
`cache-embedded-mtls-rotation-interval-days` to change this.

## Running inside a service mesh

When using a service mesh like Istio, you might need to allow a direct
mTLS communication between the {project_name} Pods to allow for the
mutual authentication to work. Otherwise, you might see error messages
like `JGRP000006:` `failed` `accepting` `connection` `from` `peer`
`SSLSocket` that indicate that a wrong certificate was presented, and
the cluster will not form correctly.

You then have the option to allow direct mTLS communication between the
{project_name} Pods, or rely on the service mesh transport security to
encrypt the communication and to authenticate peers.

To allow direct mTLS communication for {project_name} when using Istio:

- Apply the following configuration to allow direct communication.

  ``` yaml
  apiVersion: security.istio.io/v1beta1
  kind: PeerAuthentication
  metadata:
    name: infinispan-allow-nomtls
  spec:
    selector:
      matchLabels:
        app: keycloak # ①
    portLevelMtls:
      "7800": # ②
        mode: PERMISSIVE
  ```

  <div class="callout-list">

  1.  Update the labels to match your {project_name} deployment.

  2.  Port 7800 is the default. Adjust it if you change the data
      transmission port.

  </div>

As an alternative, to disable the mTLS communication, and rely on the
service mesh to encrypt the traffic:

- Set the option `cache-embedded-mtls-enabled` to `false`.

- Configure your service mesh to authorize only traffic from other
  {project_name} Pods for the data transmission port (default: 7800).

## Providing your own keys and certificates

Although not recommended for standard setups, if it is essential in a
specific setup, you can configure the keystore with the certificate for
the transport stack manually. `cache-embedded-mtls-key-store-file` sets
the path to the keystore, and `cache-embedded-mtls-key-store-password`
sets the password to decrypt it. The truststore contains the valid
certificates to accept connection from, and it can be configured with
`cache-embedded-mtls-trust-store-file` (path to the truststore), and
`cache-embedded-mtls-trust-store-password` (password to decrypt it). To
restrict unauthorized access, always use a self-signed certificate for
each {project_name} deployment.

# Network Ports

To ensure a healthy {project_name} clustering, some network ports need
to be open. The table below shows the TCP ports that need to be open for
the `jdbc-ping` stack, and a description of the traffic that goes
through it.

| Port | Option | Property | Description |
|----|----|----|----|
| `7800` | `cache-embedded-network-bind-port` | `jgroups.bind.port` | Unicast data transmission. |
| `57800` |  | `jgroups.fd.port-offset` | Failure detection by protocol `FD_SOCK2`. It listens to the abrupt closing of a socket to suspect a {project_name} server failure. The `jgroups.fd.port-offset` property defines the offset from the `cache-embedded-network-bind-port` option or `jgroups.bind.port` property. By default, the offset is set to 50000, making the failure detection port 57800. |

> [!NOTE]
> If an option is not available for the port you require, configure it
> using a system property `-D<property>=<value>` in your
> `JAVA_OPTS_APPEND` environment variable or in your CLI command.

# Network bind address

To ensure a healthy {project_name} clustering, the network port must be
bound on an interface that is accessible from all other nodes of the
cluster.

By default, it picks a site local (non-routable) IP address, for
example, from the 192.168.0.0/16 or 10.0.0.0/8 address range.

To override the address, set the option
`cache-embedded-network-bind-address=<IP>`.

The following special values are also recognized:

| Value | Description |
|----|----|
| `GLOBAL` | Picks a global IP address if available. If not available, it falls back to `SITE_LOCAL`. |
| `SITE_LOCAL` | Picks a site-local (non-routable) IP address (for example, from the 192.168.0.0 or 10.0.0.0 address ranges). This is the default value. |
| `LINK_LOCAL` | Picks a link-local IP address from 169.254.1.0 through 169.254.254.255. |
| `NON_LOOPBACK` | Picks any non-loopback address. |
| `LOOPBACK` | Picks a loopback address (for example, 127.0.0.1). |
| `match-interface:<regex>` | Picks an address that matches a pattern against the interface name. For example, `match-interface:tun0` or `match-interface:eth.*`. |
| `match-address:<regex>` | Picks an address that matches a pattern against the host address. For example, `match-address:192.168.*`. |
| `match-host:<regex>` | Picks an address that matches a pattern against the host name. For example, `match-host:linux.*`. |

To set up for IPv6 only and have {project_name} pick the bind address
automatically, use the following settings:

``` bash
export JAVA_OPTS_APPEND="-Djava.net.preferIPv4Stack=false -Djava.net.preferIPv6Addresses=true"
```

For more details about JGroups transport, check the [JGroups
documentation page](http://jgroups.org/manual5/index.html#Transport) or
the {infinispan_embedding_docs}#cluster-transport\[Infinispan
documentation page\].

# Running instances on different networks

If you run {project_name} instances on different networks, for example
behind firewalls or in containers, the different instances will not be
able to reach each other by their local IP address. In such a case, set
up a port forwarding rule (sometimes called “virtual server”) to their
local IP address.

When using port forwarding, use the following options so each node
correctly advertises its external address to the other nodes:

| Option | Description |
|----|----|
| `cache-embedded-network-external-port` | Port that other instances in the {project_name} cluster should use to contact this node. |
| `cache-embedded-network-external-address` | IP address that other instances in the {project_name} should use to contact this node. |

# Verify cluster and network health

This section provides methods to verify that your {project_name} cluster
has formed correctly and that network communication between instances is
functioning as expected. It is crucial to perform these checks after
deployment to ensure high availability and data consistency.

To verify if the cluster is formed properly, check one of these
locations:

- Admin UI

  Access the {project_name} Web UI, typically available at
  `https://<your-host>/admin/master/console/#/master/providers`. Under
  the **Provider Info** section, locate the **connectionsInfinispan**
  entry. Click on **Show more** to expand its details. You should find
  information about the cluster status and the health of individual
  caches.

  ![Infinispan Cluster Information in Web
  UI](server/infinispan_info.png)

<!-- -->

- Logs

  Infinispan logs a cluster view every time a new instance joins or
  leaves the cluster. Search for log entries with the ID `ISPN000094`.

  A healthy cluster view will show all expected nodes. For example:

  ``` text
  ISPN000094: Received new cluster view for channel ISPN: [node1-26186|1] (2) [node1-26186, node2-37007]
  ```

  This log entry indicates that the cluster named "ISPN" currently has 2
  nodes: `node1-26186` and `node2-37007`. The `(2)` confirms the total
  number of nodes in the cluster.

<!-- -->

- Metrics

  {project_name} exposes Infinispan metrics via a Prometheus endpoint,
  which can be visualized in tools like Grafana. The metric
  `vendor_cluster_size` shows the current number of instances in the
  cluster. You should verify that this metric matches the expected
  number of running instances configured in your cluster.

  Refer to \<@links.observability
  id="metrics-for-troubleshooting-clustering-and-network"
  anchor="\_cluster_size"/\> for more information.

# Exposing metrics from caches

Metrics from caches are automatically exposed when the metrics are
enabled.

To enable histograms for the cache metrics, set
`cache-metrics-histograms-enabled` to `true`. While these metrics
provide more insights into the latency distribution, collecting them
might have a performance impact, so you should be cautious to activate
them in an already saturated system.

\<@kc.start parameters="--metrics-enabled=true
--cache-metrics-histograms-enabled=true"/\>

For more details about how to enable metrics, see \<@links.observability
id="configuration-metrics"/\>.

\<@opts.printRelevantOptions includedOptions="cache cache-**"
excludedOptions="cache-embedded-** cache-remote-\*"\>

## Embedded Cache

\<@opts.includeOptions includedOptions="cache-embedded-\*"/\>

## Remote Cache

\<@opts.includeOptions includedOptions="cache-remote-\*"/\>

\</@opts.printRelevantOptions\>

\</@tmpl.guide\>
