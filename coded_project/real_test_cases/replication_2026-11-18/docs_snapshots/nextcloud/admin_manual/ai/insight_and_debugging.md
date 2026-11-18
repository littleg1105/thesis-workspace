# Insight and debugging

<div id="ai-insight-and-debugging">

In order to gain insights and debug AI tasks, there are a number of occ commands available in the <span class="title-ref">taskprocessing</span> namespace.

</div>

All commands listed here accept an <span class="title-ref">--output</span> parameter that can be set to <span class="title-ref">plain</span>, <span class="title-ref">json</span> or <span class="title-ref">json_pretty</span>.

Tasks are retained in the database for 6 months. Note, however, that there is no strict write-only guarantee for these logs. This means Nextcloud will not change the task logs in the database once the task has ended, but any administrator with database access has the power to change them.

## Get a task by id

    $ occ taskprocessing:task:get <task-id>

For example

    $ occ taskprocessing:task:get --output=json_pretty 42
    {
      "id": 1,
      "type": "core:text2text:chat",
      "lastUpdated": 1759739466,
      "status": "STATUS_SUCCESSFUL",
      "userId": "admin",
      "appId": "assistant:chatty-llm",
      "input": {
        "system_prompt": "This is a conversation in a specific language between the user and you, Nextcloud Assistant. You are a kind, polite and helpful AI that helps the user to the best of its abilities. If you do not understand something, you will ask for clarification. Detect the language that the user is using. Make sure to use the same language in your response. Do not mention the language explicitly.",
        "input": "What's the weather in Berlin today?",
        "history": []
      },
      "output": {
        "output": "I'm happy to help, but I'm a large language model, I don't have real-time access to current weather conditions. However, I can suggest checking a reliable weather website or app, such as AccuWeather or OpenWeatherMap, for the most up-to-date information on the weather in Karlsruhe today. Would you like me to help with anything else?"
      },
      "customId": "chatty-llm:1",
      "completionExpectedAt": 1759739513,
      "progress": 1,
      "scheduledAt": 1759739453,
      "startedAt": 1759739455,
      "endedAt": 1759739466,
      "allowCleanup": true,
      "error_message": null
    }

Each task has the following fields:

> - <span class="title-ref">id</span> The internal ID of the task, also referenced in user-facing error messages in case something goes wrong
> - <span class="title-ref">type</span> The type of the task
> - <span class="title-ref">status</span> The current status of the task (can be either <span class="title-ref">"STATUS_CANCELLED"</span>, <span class="title-ref">"STATUS_FAILED"</span>, <span class="title-ref">"STATUS_SUCCESSFUL"</span>, <span class="title-ref">"STATUS_SCHEDULED"</span>, <span class="title-ref">"STATUS_RUNNING"</span>, or <span class="title-ref">"STATUS_UNKNOWN"</span>)
> - <span class="title-ref">userId</span> The Id of the user who requested the task
> - <span class="title-ref">lastUpdated</span> When the task was last updated
> - <span class="title-ref">scheduledAt</span> When the task was scheduled/created
> - <span class="title-ref">startedAt</span> When the task was started to be processed by the set task processing provider
> - <span class="title-ref">completionExpectedAt</span> When the system expects/expected the task to be finished
> - <span class="title-ref">endedAt</span> When the task finished be it successfully or unsuccessfully
> - <span class="title-ref">appid</span> The ID of the app that scheduled the task
> - <span class="title-ref">input</span> The values that were part of the task input
> - <span class="title-ref">output</span> The values that were part of the task output
> - <span class="title-ref">error_message</span> The error message in case the task failed

## List and filter tasks

    $ occ taskprocessing:task:list [options]

    -u, --userIdFilter[=USERIDFILTER]        only get the tasks for one user ID
    -t, --type[=TYPE]                        only get the tasks for one task type
        --appId[=APPID]                      only get the tasks for one app ID
        --customID[=CUSTOMID]                only get the tasks for one custom ID
    -s, --status[=STATUS]                    only get the tests that have a specific status
        --scheduledAfter[=SCHEDULEDAFTER]    only get the tasks that were scheduled after a specific date (Unix timestamp)
        --endedBefore[=ENDEDBEFORE]          only get the tasks that ended before a specific date (Unix timestamp)

For example

    $ occ taskprocessing:task:list --output=json_pretty --status=3 --scheduledAfter=1759740266 --endedBefore=1759743900
    [
      {
         ...
      }
    ]
