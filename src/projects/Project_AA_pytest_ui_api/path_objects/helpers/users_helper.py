from ..users import Users


class UsersHelper(Users):
    USER_COUNT = 0

    def __init__(self, client):
        super().__init__(client)

    def perform_get_token_save_in_kwargs(self, env_user_count=1):
        self.req_kwargs.reset()
        self.req_kwargs.files = {
            "username": (None, self.client.env.get("user" + str(env_user_count))),
            "password": (None, self.client.env.get("pass" + str(env_user_count))),
        }
        res = self.login_a_user(**self.req_kwargs.kwargs)
        if res.response.status_code == 200:
            access_token = res.response.json()["access_token"]
            self.logger.info("Got the token")
            self.env.set("access_token" + str(env_user_count), access_token)
            self.req_kwargs.reset()
            self.req_kwargs.add_to_headers_authorization_bearer_token(access_token)
        else:
            self.logger.error(f"Unable to get token, response: {res.response.text}")

    def perform_refresh_user_count(self):
        res = self.get_all_users()
        if res.response.status_code == 200:
            UsersHelper.USER_COUNT = len(res.response.json()["users"])
            self.logger.debug(f"Updated User Count: {UsersHelper.USER_COUNT}")
        else:
            self.logger.error(
                f"Unable to update the User Count, Status Code: {res.response.status_code}, Response: {res.response.text}"
            )
        return UsersHelper.USER_COUNT

    def perform_add_a_user_and_get_id(self, increment_by):
        new_user_id = self.client.env.get("user_count") + increment_by
        self.client.req_kwargs.json = {
            "email": "a" + str(new_user_id) + "@email.com",
            "password": "1234",
            "first_name": "a",
            "last_name": str(new_user_id),
        }
        res = self.client.users.create_a_user(**self.client.req_kwargs.kwargs)
        if res.response.status_code == 201:
            self.logger.info(f"Created new user of id: {new_user_id}")
            return new_user_id
        else:
            self.logger.error(
                f"Unable to create new user, Status Code: {res.response.status_code}, Response: {res.response.text}"
            )

    def perform_delete_user_by_user_id(self, user_id):
        self.perform_get_token_save_in_kwargs()
        res = self.delete_a_user_by_id(user_id, **self.req_kwargs.kwargs)
        if res.response.status_code == 204:
            self.logger.info(f"User is deleted with ID: {user_id}")
        else:
            self.logger.error(
                f"Unable to delete the user, response: {res.response.text}"
            )
