# Passages for story GR-RP-001

These are the passages that the tool read for this story, from both versions of the tool, in the order of their titles. The numbers here are new; they are not the numbers that the tool saw. A requirement can use any source or none.

## Source 1: alerting/fundamentals/alert-rule-evaluation/_index.md > Alert rule evaluation

Section: Alert rule evaluation

The criteria determining when an alert rule fires are based on three settings:

- [Evaluation group](#evaluation-group): how frequently the alert rule is evaluated.
- [Pending period](#pending-period): how long the condition must be met to start firing.
- [Keep firing for](#pending-period): how long the alert continues to fire after the condition is no longer met.

  {{< figure src="/media/docs/alerting/alert-rule-evaluation-2.png" max-width="750px" alt="Set the evaluation behavior of the alert rule in Grafana." caption="Set alert rule evaluation" >}}

These settings affect how alert instances progress through their lifecycle.

## Source 2: alerting/fundamentals/alert-rule-evaluation/_index.md > Alert rule evaluation > Alerting lifecycle

Section: Alert rule evaluation > Alerting lifecycle

Each alert rule can generate one or more alert instances.

An alert instance transitions between these common states based on how long the alert condition remains met or not met.

| State          | Description                                                                                                                             |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| **Normal**     | The state of an alert when the condition (threshold) is not met.                                                                        |
| **Pending**    | The state of an alert that has breached the threshold but for less than the [pending period](#pending-period).                          |
| **Alerting**   | The state of an alert that has breached the threshold for longer than the [pending period](#pending-period).                            |
| **Recovering** | The state of a firing alert when the threshold is no longer breached, but for less than the [keep firing for](#keep-firing-for) period. |

{{< figure src="/media/docs/alerting/alert-rule-evaluation-basic-statediagram.png" alt="A diagram of the lifecyle of a firing alert instance." max-width="750px" >}}

If an alert rule changes (except for updates to annotations, the evaluation interval, or other internal fields), its alert instances reset to the **Normal** state, and update accordingly during the next evaluation.

{{< admonition type="note" >}}

To learn about additional alert instance states, see [No Data and Error states](ref:nodata-and-error-states).

{{< /admonition >}}

## Source 3: alerting/fundamentals/alert-rule-evaluation/_index.md > Alert rule evaluation > Evaluation example

Section: Alert rule evaluation > Evaluation example

Keep in mind:

- One alert rule can generate multiple alert instances—one for each series or dimension produced by the rule's query. Alert instances from the same alert rule may be in different states.
- Only alert instances in the **Alerting** and **Normal (Resolved)** state are routed for [notifications](ref:notifications).

Consider an alert rule with an **evaluation interval** set at every 30 seconds and a **pending period** of 90 seconds. The evaluation occurs as follows:

| Time                      | Condition | Alert instance state | Pending counter |
| ------------------------- | --------- | -------------------- | --------------- |
| 00:30 (first evaluation)  | Not met   | Normal               | -               |
| 01:00 (second evaluation) | Breached  | Pending              | 0s              |
| 01:30 (third evaluation)  | Breached  | Pending              | 30s             |
| 02:00 (fourth evaluation) | Breached  | Pending              | 60s             |
| 02:30 (fifth evaluation)  | Breached  | Alerting 📩          | 90s             |

With a **keep firing for** period of 0 seconds, the alert instance transitions immediately from **Alerting** to **Normal**, and marked as `Resolved`:

| Time                       | Condition | Alert instance state          | Pending counter |
| -------------------------- | --------- | ----------------------------- | --------------- |
| 03:00 (sixth evaluation)   | Not met   | Normal <sup>Resolved</sup> 📩 | 120s            |
| 03:30 (seventh evaluation) | Not met   | Normal                        | 150s            |

## Source 4: alerting/fundamentals/alert-rule-evaluation/_index.md > Alert rule evaluation > Evaluation group

Section: Alert rule evaluation > Evaluation group

{{< shared id="evaluation-group-basics" >}}

Every alert rule and recording rule is assigned to an evaluation group. Each evaluation group contains an **evaluation interval** that determines how frequently the rule is checked. For instance, the evaluation may occur every `10s`, `30s`, `1m`, `10m`, etc.

{{< /shared >}}

Rules can be evaluated concurrently or sequentially. For details, see [How rules are evaluated within a group](ref:evaluation-within-a-group).

## Source 5: alerting/fundamentals/alert-rule-evaluation/_index.md > Alert rule evaluation > Keep firing for

Section: Alert rule evaluation > Keep firing for

{{< shared id="keep-firing-for" >}}

You can set a **Keep firing for** period to avoid repeated firing-resolving-firing notifications caused by flapping conditions.

When the alert condition is no longer met during the **Alerting** state, the alert instance enters the **Recovering** state.

{{< /shared >}}

- **Alerting** → **Recovering** → **Normal (Resolved)**<sup>\*</sup>
- After the **Keep firing for** period elapses, the alert transitions to the **Normal** state and is marked as **Resolved**.
- If the alert condition is met again, the alert transitions back to the **Alerting** state, and no new notifications are sent.

You can also set the **Keep firing for** period to zero to skip the **Recovering** state entirely.

## Source 6: alerting/fundamentals/alert-rule-evaluation/_index.md > Alert rule evaluation > Notification routing

Section: Alert rule evaluation > Notification routing

Alert instances are routed for [notifications](ref:notifications) in two scenarios:

1. When they transition to the **Alerting** state.
2. When they transition to **Normal** state and marked as `Resolved`, either from the **Alerting** or **Recovering** state.

## Source 7: alerting/fundamentals/alert-rule-evaluation/_index.md > Alert rule evaluation > Pending period

Section: Alert rule evaluation > Pending period

{{< shared id="pending-period-basics" >}}

You can set a **Pending period** to prevent unnecessary notifications caused by temporary issues.

When the alert condition is met, the alert instance enters the **Pending** state. It remains in this state until the condition has been continuously true for the entire **Pending period**.

This ensures the condition breach is stable before the alert transitions to the **Alerting** state and routed for notification.

{{< /shared >}}

- **Normal** -> **Pending** -> **Alerting**<sup>\*</sup>

You can also set the **Pending period** to zero to skip the **Pending** state entirely and transition to **Alerting** immediately.

## Source 8: alerting/set-up/configure-high-availability/_index.md > Configure high availability

Section: Configure high availability

Grafana Alerting uses the Prometheus model of separating the evaluation of alert rules from the delivering of notifications. In this model, the evaluation of alert rules is done in the alert generator and the delivering of notifications is done in the alert receiver. In Grafana Alerting, the alert generator is the Scheduler and the receiver is the Alertmanager.

{{< figure src="/static/img/docs/alerting/unified/high-availability-ua.png" class="docs-image--no-shadow" max-width= "750px" caption="High availability" >}}

When running multiple instances of Grafana, all alert rules are evaluated on all instances. You can think of the evaluation of alert rules as being duplicated by the number of running Grafana instances. This is how Grafana Alerting makes sure that as long as at least one Grafana instance is working, alert rules are still be evaluated and notifications for alerts are still sent.

You can find this duplication in state history and it is a good way to [verify your high availability setup](#verify-your-high-availability-setup).

While the alert generator evaluates all alert rules on all instances, the alert receiver makes a best-effort attempt to avoid duplicate notifications. The alertmanagers use a gossip protocol to share information between them to prevent sending duplicated notifications.

Alertmanager chooses availability over consistency, which may result in occasional duplicated or out-of-order notifications. It takes the opinion that duplicate or out-of-order notifications are better than no notifications.

Alertmanagers also gossip silences, which means a silence created on one Grafana instance is replicated to all other Grafana instances. Both notifications and silences are persisted to the database periodically, and during graceful shut down.

## Source 9: alerting/set-up/configure-high-availability/_index.md > Configure high availability > Enable alerting high availability using Memberlist

Section: Configure high availability > Enable alerting high availability using Memberlist

**Before you begin**

Since gossiping of notifications and silences uses both TCP and UDP port `9094`, ensure that each Grafana instance is able to accept incoming connections on these ports.

**To enable high availability support:**

1. In your custom configuration file ($WORKING_DIR/conf/custom.ini), go to the `[unified_alerting]` section.
1. Set `[ha_peers]` to the number of hosts for each Grafana instance in the cluster (using a format of host:port), for example, `ha_peers=10.0.0.5:9094,10.0.0.6:9094,10.0.0.7:9094`.
   You must have at least one (1) Grafana instance added to the `ha_peers` section.
1. Set `[ha_listen_address]` to the instance IP address using a format of `host:port` (or the [Pod's](https://kubernetes.io/docs/concepts/workloads/pods/) IP in the case of using Kubernetes).
   By default, it is set to listen to all interfaces (`0.0.0.0`).
1. Set `[ha_advertise_address]` to the instance's hostname or IP address in the format "host:port". Use this setting when the instance is behind NAT (Network Address Translation), such as in Docker Swarm or Kubernetes service, where external and internal addresses differ. This address helps other cluster instances communicate with it. The setting is optional.
1. Set `[ha_peer_timeout]` in the `[unified_alerting]` section of the custom.ini to specify the time to wait for an instance to send a notification via the Alertmanager. The default value is 15s, but it may increase if Grafana servers are located in different geographic regions or if the network latency between them is high.

For a demo, see this [example using Docker Compose](https://github.com/grafana/alerting-ha-docker-examples/tree/main/memberlist).

## Source 10: alerting/set-up/configure-high-availability/_index.md > Configure high availability > Enable alerting high availability using Redis

Section: Configure high availability > Enable alerting high availability using Redis

As an alternative to Memberlist, you can configure Redis to enable high availability. Redis standalone, Redis Cluster and Redis Sentinel modes are supported.

{{< admonition type="note" >}}

Memberlist is the preferred option for high availability. Use Redis only in environments where direct communication between Grafana servers is not possible, such as when TCP or UDP ports are blocked.

{{< /admonition >}}

1. Make sure you have a Redis server that supports pub/sub. If you use a proxy in front of your Redis cluster, make sure the proxy supports pub/sub.
1. In your custom configuration file ($WORKING_DIR/conf/custom.ini), go to the `[unified_alerting]` section.
1. Set `ha_redis_address` to the Redis server address or addresses Grafana should connect to. It can be a single Redis address if using Redis standalone, or a list of comma-separated addresses if using Redis Cluster or Sentinel.
1. Optional: Set `ha_redis_cluster_mode_enabled` to `true` if you are using Redis Cluster.
1. Optional: Set `ha_redis_sentinel_mode_enabled` to `true` if you are using Redis Sentinel. Also set `ha_redis_sentinel_master_name` to the Redis Sentinel master name.
1. Optional: Set the username and password if authentication is enabled on the Redis server using `ha_redis_username` and `ha_redis_password`.
1. Optional: Set the username and password if authentication is enabled on Redis Sentinel using `ha_redis_sentinel_username` and `ha_redis_sentinel_password`.
1. Optional: Set `ha_redis_prefix` to something unique if you plan to share the Redis server with multiple Grafana instances.
1. Optional: Set `ha_redis_tls_enabled` to `true` and configure the corresponding `ha_redis_tls_*` fields to secure communications between Grafana and Redis with Transport Layer Security (TLS).
1. Set `[ha_advertise_address]` to `ha_advertise_address = "${POD_IP}:9094"` This is required if the instance doesn't have an IP address that is part of RFC 6890 with a default route.

For a demo, see this [example using Docker Compose](https://github.com/grafana/alerting-ha-docker-examples/tree/main/redis).

## Source 11: alerting/set-up/configure-high-availability/_index.md > Configure high availability > Prevent duplicate notifications

Section: Configure high availability > Prevent duplicate notifications

In high-availability mode, each Grafana instance runs its own pre-configured alertmanager to handle alert notifications.

When multiple Grafana instances are running, all alert rules are evaluated on each instance. By default, each instance sends firing alerts to its respective alertmanager. This results in notification handling being duplicated across all running Grafana instances.

Alertmanagers in HA mode communicate with each other to coordinate notification delivery. However, this setup can sometimes lead to duplicated or out-of-order notifications. By design, HA prioritizes sending duplicate notifications over the risk of missing notifications.

To avoid duplicate notifications, you can configure a shared alertmanager to manage notifications for all Grafana instances. For more information, refer to [add an external alertmanager](/docs/grafana/<GRAFANA_VERSION>/alerting/set-up/configure-alertmanager/).

## Source 12: alerting/set-up/configure-high-availability/_index.md > Configure high availability > Verify your high availability setup

Section: Configure high availability > Verify your high availability setup

via the `/metrics` endpoint in Grafana, and are not automatically collected or displayed. If you have a Prometheus instance connected to Grafana, add a `scrape_config` to scrape Grafana metrics and then query these metrics in Explore.

```yaml
- job_name: grafana
  honor_timestamps: true
  scrape_interval: 15s
  scrape_timeout: 10s
  metrics_path: /metrics
  scheme: http
  follow_redirects: true
  static_configs:
    - targets:
        - grafana:3000
```

For more information on monitoring alerting metrics, refer to [Alerting meta-monitoring](ref:meta-monitoring). For a demo, see [alerting high availability examples using Docker Compose](https://github.com/grafana/alerting-ha-docker-examples/).

## Source 13: backendSrv.ts:80 > backendSrv.ts:80

### code search hit (pattern: 'cookie.*domain')
File: packages/grafana-runtime/src/services/backendSrv.ts:80
```
* The credentials read-only property of the Request interface indicates whether the user agent should send cookies from the other domain in the case of cross-origin requests.
```

## Source 14: context_srv.ts:233 > context_srv.ts:233

### code search hit (pattern: 'session.*cookie')
File: public/app/core/services/context_srv.ts:233
```
// if a user has a session but not yet a session expiry cookie, can happen during upgrade
```

## Source 15: external_session.go:59 > external_session.go:59

### code search hit (pattern: 'session_store')
File: pkg/services/auth/external_session.go:59
```
//go:generate mockery --name ExternalSessionStore --structname MockExternalSessionStore --outpkg authtest --filename external_session_store_mock.go --output ./authtest/
```

## Source 16: index.md > Check out docs on this for more details on the below setting

Section: Check out docs on this for more details on the below setting

enable_login_token = false
```

## Source 17: session_access_checker.go:23 > session_access_checker.go:23

### code search hit (pattern: 'session.*port')
File: apps/provisioning/pkg/auth/session_access_checker.go:23
```
// sessions via GetRequester(ctx). Supports optional role-based fallback via
```

## Source 18: setting.go:1725 > setting.go:1725

### code search hit (pattern: 'cookie_name')
File: pkg/setting/setting.go:1725
```
cfg.LoginCookieName = valueAsString(auth, "login_cookie_name", "grafana_session")
```

## Source 19: user_token.go:103 > user_token.go:103

### code search hit (pattern: 'session.*cookie')
File: pkg/api/user_token.go:103
```
// Rotate the token of caller, if successful send a new session cookie.
```

## Source 20: user_token.go:82 > user_token.go:82

### code search hit (pattern: 'session.*cookie')
File: pkg/api/user_token.go:82
```
hs.log.FromContext(c.Req.Context()).Debug("Deleting session cookie")
```
