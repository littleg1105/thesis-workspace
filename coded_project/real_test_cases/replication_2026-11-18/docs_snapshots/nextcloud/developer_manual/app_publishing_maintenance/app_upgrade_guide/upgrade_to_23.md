# Upgrade to Nextcloud 23

> [!NOTE]
> Critical changes were collected [on GitHub](https://github.com/nextcloud/server/issues/27846). See the original ticket for links to the pull requests and tickets.

## Back-end changes

### Changed APIs

- `\OCP\User\Events\UserLoggedInEvent::getPassword` is now nullable because logins are possible without a password in SSO setups

### Deprecated APIs

- `\OCP\Calendar\IManager::search`: use `the new calendar search API<calendar-search>`
- `\OCP\Calendar\IManager::isEnabled`: there is no replacement
- `\OCP\Calendar\IManager::registerCalendar`: use `calendar providers<calendar-providers>`
- `\OCP\Calendar\IManager::unregisterCalendar` there is no replacement
- `\OCP\Calendar\IManager::register`: use `calendar providers<calendar-providers>`
- `\OCP\Calendar\IManager::getCalendars`: use `the new calendar API<calendar-access>`
- `\OCP\Calendar\IManager::clear`: there is no replacement

### Updated core libraries

#### `doctrine/dbal`

The Doctrine Database Abstraction Layer (dbal) powers Nextcloud's database connection and query builder. In Nextcloud 23 this dependency was updated from 3.0 to 3.1. As a consequence the `\OC\DB\QueryBuilder\QueryBuilder::getFirstResult` method now returns `0` instead of `null` if `\OC\DB\QueryBuilder\QueryBuilder::setFirstResult` wasn't called.

## Front-end changes

### Deprecated APIs

- The <span class="title-ref">OCA.Sharing.ExternalLinkActions</span> API was deprecated in favor of <span class="title-ref">OCA.Sharing.ExternalShareAction</span>.
