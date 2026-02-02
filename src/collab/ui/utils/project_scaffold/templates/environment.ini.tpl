[urls]
test.baseURI1.homepage = ${BASE_URL}

[browser]
browser = ${BROWSER_TYPE}
headless = ${HEADLESS}
slow_mo = ${SLOW_MO}
timeout = ${TIMEOUT}
# user_data_dir: Path to persistent browser profile (for Salesforce MFA bypass)
# Set to a path like: ./browser_profile or C:/Users/user/.playwright/salesforce_profile
user_data_dir = ${USER_DATA_DIR}

[credentials]
# Add environment-specific credentials here
# username = 
# password = 
