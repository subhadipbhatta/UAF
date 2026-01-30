[application]
name = ${PROJECT_NAME}
environment = ${ENVIRONMENT}

[timeouts]
default_timeout = ${TIMEOUT}
page_load_timeout = 60000
element_timeout = 30000

[retries]
max_retries = 3
retry_delay = 1000
