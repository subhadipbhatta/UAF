import pytest


@pytest.fixture(autouse=True)
def setup_env(client):
    client.env.set("user1", "a1@email.com")
    client.env.set("pass1", "1234")
    client.env.set("user_count", 3)
    yield


@pytest.fixture()
def cleanup_users(client):
    user_ids = []
    yield user_ids
    if user_ids:
        for user_id in user_ids:
            client.logger.debug("Clean Up: Deleting User")
            client.users_helper.perform_delete_user_by_user_id(user_id)
    else:
        client.logger.debug("Nothing to clean")


class TestUsers:

    def test_get_users(self, client, logger):
        # test
        client.req_kwargs.add_to_headers_content_type("Application/json")
        client.req_kwargs.add_to_json("Abk", "name")
        client.req_kwargs.add_to_json("32", "age")
        client.req_kwargs.add_to_data("Abk", "name")
        client.req_kwargs.add_to_data("32", "age")
        client.req_kwargs.add_to_params("Abk", "name")
        client.req_kwargs.add_to_params("32", "age")
        res = client.users.get_all_users()

        # Validate
        res.is_status_code(200)
        logger.info(f"Response : {res.response.text}")
        client.req_kwargs.reset()

    def test_get_a_user(self, client, logger):
        # test
        client.users_helper.perform_get_token_save_in_kwargs()
        res = client.users.get_user_by_id(1, **client.req_kwargs.kwargs)

        # Validate
        res.is_status_code(200)
        logger.info(f"Response : {res.response.text}")

    def test_add_a_user(self, client, cleanup_users, logger):
        # test
        # client.users_helper.perform_refresh_user_count()
        user_id_count = client.env.get("user_count")+1
        client.req_kwargs.json = {
            "email": "a" + str(user_id_count) + "@email.com",
            "password": "1234",
            "first_name": "a",
            "last_name": str(user_id_count),
        }
        res = client.users.create_a_user(**client.req_kwargs.kwargs)
        if res.response.status_code == 201:
            cleanup_users.append(user_id_count)

        # Validate
        res.is_status_code(201)
        print("Test Log")

        logger.info("Test Log for logger")
        logger.info(f"Response : {res.response.text}")

    def test_add_a_user_b(self, client, cleanup_users, logger):
        # test
        user_id_count = client.env.get("user_count")+2
        client.req_kwargs.json = {
            "email": "a" + str(user_id_count) + "@email.com",
            "password": "1234",
            "first_name": "a",
            "last_name": str(user_id_count),
        }
        res = client.users.create_a_user(**client.req_kwargs.kwargs)
        if res.response.status_code == 201:
            cleanup_users.append(user_id_count)

        # Validate
        res.is_status_code(201)
        print("Test Log")

        logger.info("Test Log for logger")
        logger.info(f"Response : {res.response.text}")

    def test_update_a_user(self, client, cleanup_users, logger):
        # test
        user_id = client.users_helper.perform_add_a_user_and_get_id(3)
        client.users_helper.perform_get_token_save_in_kwargs()
        client.req_kwargs.json = {
            "email": "a" + str(user_id) + "@email.com",
            "password": "1234",
            "first_name": "aa",
            "last_name": str(user_id),
        }
        res = client.users.update_a_user_by_id(user_id, **client.req_kwargs.kwargs)
        if res.response.status_code == 200:
            cleanup_users.append(user_id)

        # Validate
        res.is_status_code(200)
        print("Test Log")

        logger.info("Test Log for logger")
        logger.info(f"Response : {res.response.text}")

    def test_delete_a_user(self, client, cleanup_users, logger):
        # test
        user_id = client.users_helper.perform_add_a_user_and_get_id(4)
        client.users_helper.perform_get_token_save_in_kwargs()
        res = client.users.delete_a_user_by_id(user_id, **client.req_kwargs.kwargs)

        # Validate
        res.is_status_code(204)
        res.validate_reason_phrase("No Content")
        print("Test Log")

        logger.info("Test Log for logger")
        logger.info(f"Response : {res.response.text}")
