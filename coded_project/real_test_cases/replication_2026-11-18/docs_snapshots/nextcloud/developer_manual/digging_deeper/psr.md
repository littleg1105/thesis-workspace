# PSR

<div class="sectionauthor">

Christoph Wurst \<<christoph@winzerhof-wurst.at>\>

</div>

On this page you find information about the implemented [php standards recommendations](https://www.php-fig.org/psr/) in Nextcloud.

## PSR-0: Autoloading

This standard has been deprecated and will be removed in Nextcloud 27. Please see the `PSR-4 section<psr4>` instead.

## PSR-3: Logger Interface

<div class="versionadded">

19

</div>

The dependency injection container can inject an instance of a `\Psr\Log\LoggerInterface`. The [PSR-3](https://www.php-fig.org/psr/psr-3/) implementation shall easy the integration of 3rd party libraries that require the [PSR-3](https://www.php-fig.org/psr/psr-3/) logger.

<div class="versionchanged">

21 Nextcloud ships version 1.1.3

</div>

<div class="versionchanged">

23 Nextcloud ships version 1.1.4

</div>

<div class="versionchanged">

30 Nextcloud ships version 2.0.0

</div>

<div class="versionchanged">

31 The `\Psr\Log\LoggerInterface` fully replaced the Nextcloud internal logging methods.

</div>

## PSR-4: Autoloading

The <span class="title-ref">PSR-4</span> standard describes how class files should be named, so Nextcloud can automatically load them. See the `classloader docs<appclassloader>` for details.

## PSR-11: Container Interface

<div class="versionadded">

20

</div>

The dependency injection container follows the [PSR-11](https://www.php-fig.org/psr/psr-11/) container interface, so you may type-hint `\Psr\Container\ContainerInterface` whenever you want an instance of a container and use `has($id)` to check for existence and `get($id)` to retrieve an instance of a service. See the `dependency injection docs <dependency-injection>` for details.

<div class="versionchanged">

22 Nextcloud ships version 1.1.1

</div>

<div class="versionchanged">

27 Nextcloud ships version 2.0.2

</div>

## PSR-20: Clock

<div class="versionadded">

27

</div>

The `\OCP\AppFramework\Utility\ITimeFactory` class follows the [PSR-20](https://www.php-fig.org/psr/psr-20/) clock interface, so you may type-hint `\PSR\Clock\ClockInterface` and then use the `now()` method whenever you want to get the current time. You can also change the timezone for the to be returned `\DateTimeImmutable` instance, by getting a new `ITimeFactory` from `ITimeFactory::withTimeZone()`.
