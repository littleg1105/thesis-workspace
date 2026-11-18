# Logging

There is a logging API that can be used to log messages from ExApps in Nextcloud.

> [!NOTE]
> You can retrieve the Nextcloud <span class="title-ref">loglevel</span> for internal ExApp usage from private <span class="title-ref">app_api</span> (after authentication) capabilities.

## Send log message (OCS)

OCS endpoint: `POST /apps/app_api/api/v1/log`

### Request data

``` json
{
    "level": "log_lvl(integer)",
    "message": "message",
}
```

The possible values of `log_lvl` are described here: [Nextcloud Log level](https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/logging_configuration.html#log-level)

### Response data

If no error occurs, an empty response with status code 200 is returned. If the ExApp is not found or disabled, or the <span class="title-ref">loglevel</span> is invalid, an OCS Bad Request is returned.
