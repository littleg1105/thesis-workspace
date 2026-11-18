# `OCP\Accounts\UserUpdatedEvent`

<div class="versionadded">

28

</div>

This event is triggered when the account data of a user was updated.

# `OCP\App\Events\AppDisableEvent`

<div class="versionadded">

27

</div>

This event is triggered when an app is disabled.

# `OCP\App\Events\AppEnableEvent`

<div class="versionadded">

27

</div>

This event is triggered when an app is enabled.

# `OCP\App\Events\AppUpdateEvent`

<div class="versionadded">

27

</div>

This event is triggered when an app is updated.

# `OCP\App\ManagerEvent`

<div class="versionadded">

9

</div>

Class ManagerEvent

# `OCP\AppFramework\Http\Events\BeforeLoginTemplateRenderedEvent`

<div class="versionadded">

28

</div>

Emitted before the rendering step of the login TemplateResponse.

# `OCP\AppFramework\Http\Events\BeforeTemplateRenderedEvent`

<div class="versionadded">

20

</div>

Emitted before the rendering step of each TemplateResponse. The event holds a flag that specifies if an user is logged in.

# `OCP\Authentication\Events\AnyLoginFailedEvent`

<div class="versionadded">

26

</div>

Emitted when the authentication fails

# `OCP\Authentication\Events\LoginFailedEvent`

<div class="versionadded">

19

</div>

Emitted when the authentication fails, but only if the login name can be associated with an existing user.

# `OCP\Authentication\Events\TokenInvalidatedEvent`

<div class="versionadded">

32

</div>

Emitted when an authentication token is invalidated.

# `OCP\Authentication\TwoFactorAuth\RegistryEvent`

<div class="versionadded">

15

</div>

# `OCP\Authentication\TwoFactorAuth\TwoFactorProviderChallengeFailed`

<div class="versionadded">

28

</div>

# `OCP\Authentication\TwoFactorAuth\TwoFactorProviderChallengePassed`

<div class="versionadded">

28

</div>

# `OCP\Authentication\TwoFactorAuth\TwoFactorProviderDisabled`

<div class="versionadded">

20

</div>

# `OCP\Authentication\TwoFactorAuth\TwoFactorProviderForUserDisabled`

<div class="versionadded">

22

</div>

# `OCP\Authentication\TwoFactorAuth\TwoFactorProviderForUserEnabled`

<div class="versionadded">

22

</div>

# `OCP\Authentication\TwoFactorAuth\TwoFactorProviderForUserRegistered`

<div class="versionadded">

28

</div>

# `OCP\Authentication\TwoFactorAuth\TwoFactorProviderForUserUnregistered`

<div class="versionadded">

28

</div>

# `OCP\Authentication\TwoFactorAuth\TwoFactorProviderUserDeleted`

<div class="versionadded">

28

</div>

# `OCP\BeforeSabrePubliclyLoadedEvent`

<div class="versionadded">

26

</div>

Dispatched before Sabre is loaded when accessing public webdav endpoints This can be used to inject a Sabre plugin for example

# `OCP\Calendar\Events\CalendarObjectCreatedEvent`

<div class="versionadded">

32

</div>

# `OCP\Calendar\Events\CalendarObjectDeletedEvent`

<div class="versionadded">

32

</div>

# `OCP\Calendar\Events\CalendarObjectMovedEvent`

<div class="versionadded">

32

</div>

# `OCP\Calendar\Events\CalendarObjectMovedToTrashEvent`

<div class="versionadded">

32

</div>

# `OCP\Calendar\Events\CalendarObjectRestoredEvent`

<div class="versionadded">

32

</div>

# `OCP\Calendar\Events\CalendarObjectUpdatedEvent`

<div class="versionadded">

32

</div>

# `OCP\Collaboration\AutoComplete\AutoCompleteEvent`

<div class="versionadded">

16

</div>

# `OCP\Collaboration\AutoComplete\AutoCompleteFilterEvent`

<div class="versionadded">

28

</div>

# `OCP\Collaboration\Reference\RenderReferenceEvent`

<div class="versionadded">

25

</div>

Event emitted when apps might render references like link previews or smart picker widgets. This can be used to inject scripts for extending that. Further details can be found in the `Reference providers` deep dive.

# `OCP\Collaboration\Resources\LoadAdditionalScriptsEvent`

<div class="versionadded">

25

</div>

This event is used by apps to register their own frontend scripts for integrating projects in their app. Apps also need to dispatch the event in order to load scripts during page load

# `OCP\Comments\CommentsEntityEvent`

<div class="versionadded">

9.1

</div>

<div class="versionchanged">

28.0.0 Dispatched as a typed event

</div>

Class CommentsEntityEvent

# `OCP\Comments\CommentsEvent`

<div class="versionadded">

9

</div>

Class CommentsEvent

# `OCP\Config\BeforePreferenceDeletedEvent`

<div class="versionadded">

25

</div>

# `OCP\Config\BeforePreferenceSetEvent`

<div class="versionadded">

25

</div>

# `OCP\Console\ConsoleEvent`

<div class="versionadded">

9

</div>

Class ConsoleEvent

# `OCP\Contacts\Events\ContactInteractedWithEvent`

<div class="versionadded">

19

</div>

An event that allows apps to notify other components about an interaction between two users. This can be used to build better recommendations and suggestions in user interfaces. Emitters should add at least one identifier (uid, email, federated cloud ID) of the recipient of the interaction.

# `OCP\DB\Events\AddMissingColumnsEvent`

<div class="versionadded">

28

</div>

Event to allow apps to register information about missing database columns This event will be dispatched for checking on the admin settings and when running occ db:add-missing-columns which will then create those columns

# `OCP\DB\Events\AddMissingIndicesEvent`

<div class="versionadded">

28

</div>

Event to allow apps to register information about missing database indices This event will be dispatched for checking on the admin settings and when running occ db:add-missing-indices which will then create those indices

# `OCP\DB\Events\AddMissingPrimaryKeyEvent`

<div class="versionadded">

28

</div>

Event to allow apps to register information about missing database primary keys This event will be dispatched for checking on the admin settings and when running occ db:add-missing-primary-keys which will then create those keys

# `OCP\DirectEditing\RegisterDirectEditorEvent`

<div class="versionadded">

18

</div>

Event to allow to register the direct editor.

# `OCP\EventDispatcher\GenericEvent`

<div class="versionadded">

18

</div>

Class GenericEvent convenience re-implementation of SymfonyComponentGenericEvent against OCPEventDispatcherEvent

# `OCP\Federation\Events\TrustedServerRemovedEvent`

<div class="versionadded">

25

</div>

# `OCP\Files\Cache\AbstractCacheEvent`

<div class="versionadded">

22

</div>

# `OCP\Files\Cache\CacheEntryInsertedEvent`

<div class="versionadded">

21

</div>

Event for when an existing entry in the cache gets inserted

# `OCP\Files\Cache\CacheEntryRemovedEvent`

<div class="versionadded">

21

</div>

Event for when an existing entry in the cache gets removed

# `OCP\Files\Cache\CacheEntryUpdatedEvent`

<div class="versionadded">

21

</div>

Event for when an existing entry in the cache gets updated

# `OCP\Files\Cache\CacheInsertEvent`

<div class="versionadded">

16

</div>

Event for when a new entry gets added to the cache

# `OCP\Files\Cache\CacheUpdateEvent`

<div class="versionadded">

16

</div>

Event for when an existing entry in the cache gets updated

# `OCP\Files\Config\Event\UserMountAddedEvent`

<div class="versionadded">

31

</div>

Event emitted when a user mount was added.

# `OCP\Files\Config\Event\UserMountRemovedEvent`

<div class="versionadded">

31

</div>

Event emitted when a user mount was removed.

# `OCP\Files\Config\Event\UserMountUpdatedEvent`

<div class="versionadded">

31

</div>

Event emitted when a user mount was moved.

# `OCP\Files\Events\BeforeDirectFileDownloadEvent`

<div class="versionadded">

25

</div>

This event is triggered when a user tries to download a file directly.

# `OCP\Files\Events\BeforeFileScannedEvent`

<div class="versionadded">

18

</div>

# `OCP\Files\Events\BeforeFileSystemSetupEvent`

<div class="versionadded">

31

</div>

Event triggered before the file system is setup

# `OCP\Files\Events\BeforeFolderScannedEvent`

<div class="versionadded">

18

</div>

# `OCP\Files\Events\BeforeZipCreatedEvent`

<div class="versionadded">

25

</div>

This event is triggered before a archive is created when a user requested downloading a folder or multiple files. By setting <span class="title-ref">successful</span> to false the tar creation can be aborted and the download denied.

# `OCP\Files\Events\FileCacheUpdated`

<div class="versionadded">

18

</div>

# `OCP\Files\Events\FileScannedEvent`

<div class="versionadded">

18

</div>

# `OCP\Files\Events\FolderScannedEvent`

<div class="versionadded">

18

</div>

# `OCP\Files\Events\InvalidateMountCacheEvent`

<div class="versionadded">

24

</div>

Used to notify the filesystem setup manager that the available mounts for a user have changed

# `OCP\Files\Events\Node\BeforeNodeCopiedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\BeforeNodeCreatedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\BeforeNodeDeletedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\BeforeNodeReadEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\BeforeNodeRenamedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\BeforeNodeTouchedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\BeforeNodeWrittenEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\FilesystemTornDownEvent`

<div class="versionadded">

24

</div>

Event fired after the filesystem has been torn down

# `OCP\Files\Events\Node\NodeCopiedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\NodeCreatedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\NodeDeletedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\NodeRenamedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\NodeTouchedEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\Node\NodeWrittenEvent`

<div class="versionadded">

20

</div>

# `OCP\Files\Events\NodeAddedToCache`

<div class="versionadded">

18

</div>

# `OCP\Files\Events\NodeAddedToFavorite`

<div class="versionadded">

28

</div>

# `OCP\Files\Events\NodeRemovedFromCache`

<div class="versionadded">

18

</div>

# `OCP\Files\Events\NodeRemovedFromFavorite`

<div class="versionadded">

28

</div>

# `OCP\Files\Template\BeforeGetTemplatesEvent`

<div class="versionadded">

30

</div>

# `OCP\Files\Template\FileCreatedFromTemplateEvent`

<div class="versionadded">

21

</div>

# `OCP\Files\Template\RegisterTemplateCreatorEvent`

<div class="versionadded">

30

</div>

# `OCP\FilesMetadata\Event\MetadataBackgroundEvent`

<div class="versionadded">

28

</div>

MetadataBackgroundEvent is an event similar to MetadataLiveEvent but dispatched on a background thread instead of live thread. Meaning there is no limit to the time required for the generation of your metadata.

# `OCP\FilesMetadata\Event\MetadataLiveEvent`

<div class="versionadded">

28

</div>

MetadataLiveEvent is an event initiated when a file is created or updated. The app contains the Node related to the created/updated file, and a FilesMetadata that already contains the currently known metadata.

Setting new metadata, or modifying already existing metadata with different value, will trigger the save of the metadata in the database.

# `OCP\FilesMetadata\Event\MetadataNamedEvent`

<div class="versionadded">

28

</div>

MetadataNamedEvent is an event similar to MetadataBackgroundEvent completed with a target name, used to limit the refresh of metadata only listeners capable of filtering themselves out. Meaning that when using this event, your app must implement a filter on the event's registered name returned by getName()

This event is mostly triggered when a registered name is added to the files scan  
i.e. ./occ files:scan --generate-metadata \[name\]

# `OCP\Group\Events\BeforeGroupChangedEvent`

<div class="versionadded">

26

</div>

# `OCP\Group\Events\BeforeGroupCreatedEvent`

<div class="versionadded">

18

</div>

# `OCP\Group\Events\BeforeGroupDeletedEvent`

<div class="versionadded">

18

</div>

# `OCP\Group\Events\BeforeUserAddedEvent`

<div class="versionadded">

18

</div>

# `OCP\Group\Events\BeforeUserRemovedEvent`

<div class="versionadded">

18

</div>

# `OCP\Group\Events\GroupChangedEvent`

<div class="versionadded">

26

</div>

# `OCP\Group\Events\GroupCreatedEvent`

<div class="versionadded">

18

</div>

# `OCP\Group\Events\GroupDeletedEvent`

<div class="versionadded">

18

</div>

# `OCP\Group\Events\SubAdminAddedEvent`

<div class="versionadded">

21

</div>

# `OCP\Group\Events\SubAdminRemovedEvent`

<div class="versionadded">

21

</div>

# `OCP\Group\Events\UserAddedEvent`

<div class="versionadded">

18

</div>

# `OCP\Group\Events\UserRemovedEvent`

<div class="versionadded">

18

</div>

# `OCP\Log\Audit\CriticalActionPerformedEvent`

<div class="versionadded">

22

</div>

Emitted when the admin_audit app should log an entry

# `OCP\Log\BeforeMessageLoggedEvent`

<div class="versionadded">

28

</div>

Even for when a log item is being logged

# `OCP\Mail\Events\BeforeMessageSent`

<div class="versionadded">

19

</div>

Emitted before a system mail is sent. It can be used to alter the message.

# `OCP\Navigation\Events\LoadAdditionalEntriesEvent`

<div class="versionadded">

31

</div>

# `OCP\OCM\Events\ResourceTypeRegisterEvent`

<div class="versionadded">

28

</div>

Use this event to register additional OCM resources before the API returns them in the OCM provider list and capability

# `OCP\Preview\BeforePreviewFetchedEvent`

<div class="versionadded">

25.0.1

</div>

<div class="versionchanged">

28.0.0 the constructor arguments `$width`, `$height`, `$crop` and `$mode` are no longer nullable.

</div>

<div class="versionchanged">

31.0.0 the constructor arguments `$mimeType` was added

</div>

Emitted before a file preview is being fetched. It can be used to block preview rendering by throwing a `OCP\Files\NotFoundException`

# `OCP\Profile\BeforeTemplateRenderedEvent`

<div class="versionadded">

25

</div>

Emitted before the rendering step of the public profile page happens.

# `OCP\SabrePluginEvent`

<div class="versionadded">

8.2

</div>

# `OCP\Security\CSP\AddContentSecurityPolicyEvent`

<div class="versionadded">

17

</div>

Allows to inject something into the default content policy. This is for example useful when you're injecting Javascript code into a view belonging to another controller and cannot modify its Content-Security-Policy itself. Note that the adjustment is only applied to applications that use AppFramework controllers.

WARNING: Using this API incorrectly may make the instance more insecure. Do think twice before adding whitelisting resources. Please do also note that it is not possible to use the <span class="title-ref">disallowXYZ</span> functions.

# `OCP\Security\Events\GenerateSecurePasswordEvent`

<div class="versionadded">

18

</div>

Event to request a secure password to be generated.

Since Nextcloud 31 this event also provides a `getContext` method allowing to apply different rules for different password context like account passwords or share passwords.

# `OCP\Security\Events\ValidatePasswordPolicyEvent`

<div class="versionadded">

18

</div>

This event can be emitted to request a validation of a password. If a password policy app is installed and the password is invalid, an <span class="title-ref">OCPHintException</span> will be thrown.

Since Nextcloud 31 this event also provides a `getContext` method allowing to apply different rules for different password context like account passwords or share passwords.

# `OCP\Security\FeaturePolicy\AddFeaturePolicyEvent`

<div class="versionadded">

17

</div>

Event that allows to register a feature policy header to a request.

# `OCP\Settings\Events\DeclarativeSettingsGetValueEvent`

<div class="versionadded">

29

</div>

# `OCP\Settings\Events\DeclarativeSettingsRegisterFormEvent`

<div class="versionadded">

29

</div>

# `OCP\Settings\Events\DeclarativeSettingsSetValueEvent`

<div class="versionadded">

29

</div>

# `OCP\Share\Events\BeforeShareCreatedEvent`

<div class="versionadded">

28

</div>

# `OCP\Share\Events\BeforeShareDeletedEvent`

<div class="versionadded">

28

</div>

# `OCP\Share\Events\ShareAcceptedEvent`

<div class="versionadded">

28

</div>

# `OCP\Share\Events\ShareCreatedEvent`

<div class="versionadded">

18

</div>

# `OCP\Share\Events\ShareDeletedEvent`

<div class="versionadded">

21

</div>

# `OCP\Share\Events\ShareDeletedFromSelfEvent`

<div class="versionadded">

28

</div>

# `OCP\Share\Events\VerifyMountPointEvent`

<div class="versionadded">

19

</div>

# `OCP\SpeechToText\Events\TranscriptionFailedEvent`

<div class="versionadded">

27

</div>

This Event is emitted if a transcription of a media file using a Speech-To-Text provider failed

# `OCP\SpeechToText\Events\TranscriptionSuccessfulEvent`

<div class="versionadded">

27

</div>

This Event is emitted when a transcription of a media file happened successfully

# `OCP\SystemTag\ManagerEvent`

<div class="versionadded">

9

</div>

Class ManagerEvent

# `OCP\SystemTag\MapperEvent`

<div class="versionadded">

9

</div>

Class MapperEvent

# `OCP\SystemTag\SystemTagsEntityEvent`

<div class="versionadded">

9.1

</div>

<div class="versionchanged">

28.0.0 Dispatched as a typed event

</div>

Class SystemTagsEntityEvent

# `OCP\TaskProcessing\Events\GetTaskProcessingProvidersEvent`

<div class="versionadded">

32

</div>

Event dispatched by the server to collect Task Processing Providers and custom Task Types from listeners (like AppAPI). Listeners should add their providers and task types using the addProvider() and addTaskType() methods.

# `OCP\TaskProcessing\Events\TaskFailedEvent`

<div class="versionadded">

30

</div>

# `OCP\TaskProcessing\Events\TaskSuccessfulEvent`

<div class="versionadded">

30

</div>

# `OCP\TextProcessing\Events\TaskFailedEvent`

<div class="versionadded">

27.1

</div>

# `OCP\TextProcessing\Events\TaskSuccessfulEvent`

<div class="versionadded">

27.1

</div>

# `OCP\TextToImage\Events\TaskFailedEvent`

<div class="versionadded">

28

</div>

# `OCP\TextToImage\Events\TaskSuccessfulEvent`

<div class="versionadded">

28

</div>

# `OCP\User\Events\BeforePasswordUpdatedEvent`

<div class="versionadded">

18

</div>

Emitted before the user password is updated.

# `OCP\User\Events\BeforeUserCreatedEvent`

<div class="versionadded">

18

</div>

Emitted before a new user is created on the back-end.

# `OCP\User\Events\BeforeUserDeletedEvent`

<div class="versionadded">

18

</div>

# `OCP\User\Events\BeforeUserIdUnassignedEvent`

<div class="versionadded">

31

</div>

Emitted before removing the mapping between an external user and an internal userid

# `OCP\User\Events\BeforeUserLoggedInEvent`

<div class="versionadded">

18

</div>

# `OCP\User\Events\BeforeUserLoggedInWithCookieEvent`

<div class="versionadded">

18

</div>

Emitted before a user is logged in via remember-me cookies.

# `OCP\User\Events\BeforeUserLoggedOutEvent`

<div class="versionadded">

18

</div>

Emitted before a user is logged out.

# `OCP\User\Events\OutOfOfficeChangedEvent`

<div class="versionadded">

28

</div>

Emitted when a user's out-of-office period has changed

# `OCP\User\Events\OutOfOfficeClearedEvent`

<div class="versionadded">

28

</div>

Emitted when a user's out-of-office period is cleared

# `OCP\User\Events\OutOfOfficeEndedEvent`

<div class="versionadded">

28

</div>

Emitted when a user's out-of-office period ended

# `OCP\User\Events\OutOfOfficeScheduledEvent`

<div class="versionadded">

28

</div>

Emitted when a user's out-of-office period is scheduled

# `OCP\User\Events\OutOfOfficeStartedEvent`

<div class="versionadded">

28

</div>

Emitted when a user's out-of-office period started

# `OCP\User\Events\PasswordUpdatedEvent`

<div class="versionadded">

18

</div>

Emitted when the user password has been updated.

# `OCP\User\Events\PostLoginEvent`

<div class="versionadded">

18

</div>

# `OCP\User\Events\UserChangedEvent`

<div class="versionadded">

18

</div>

# `OCP\User\Events\UserCreatedEvent`

<div class="versionadded">

18

</div>

Emitted when a new user has been created on the back-end.

# `OCP\User\Events\UserDeletedEvent`

<div class="versionadded">

18

</div>

# `OCP\User\Events\UserFirstTimeLoggedInEvent`

<div class="versionadded">

28

</div>

# `OCP\User\Events\UserIdAssignedEvent`

<div class="versionadded">

31

</div>

Emitted by backends (like user_ldap) when a user created externally is mapped for the first time and assigned a userid

# `OCP\User\Events\UserIdUnassignedEvent`

<div class="versionadded">

31

</div>

Emitted after removing the mapping between an external user and an internal userid

# `OCP\User\Events\UserLiveStatusEvent`

<div class="versionadded">

20

</div>

# `OCP\User\Events\UserLoggedInEvent`

<div class="versionadded">

18

</div>

# `OCP\User\Events\UserLoggedInWithCookieEvent`

<div class="versionadded">

18

</div>

Emitted when a user has been successfully logged in via remember-me cookies.

# `OCP\User\Events\UserLoggedOutEvent`

<div class="versionadded">

18

</div>

Emitted when a user has been logged out successfully.

# `OCP\User\GetQuotaEvent`

<div class="versionadded">

20

</div>

Event to allow apps to

# `OCP\WorkflowEngine\Events\LoadSettingsScriptsEvent`

<div class="versionadded">

20

</div>

Emitted when the workflow engine settings page is loaded.

# `OCP\WorkflowEngine\Events\RegisterChecksEvent`

<div class="versionadded">

18

</div>

# `OCP\WorkflowEngine\Events\RegisterEntitiesEvent`

<div class="versionadded">

18

</div>

# `OCP\WorkflowEngine\Events\RegisterOperationsEvent`

<div class="versionadded">

18

</div>
