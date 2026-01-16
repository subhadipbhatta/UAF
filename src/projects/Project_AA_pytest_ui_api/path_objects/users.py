from collab.restapi.base.base_path import BasePath
from collab.restapi.request.request_decorators import Methods


class Users(BasePath):
    def __init__(self, client):
        super().__init__(client)

    @Methods.get(path="/api/users/{user_id}", path_params=["user_id"])
    def get_user_by_id(self, user_id, **kwargs):
        pass

    @Methods.get(path="/api/users/")
    def get_all_users(self, **kwargs):
        pass

    @Methods.post(path="/api/users/")
    def create_a_user(self, **kwargs):
        pass

    @Methods.put(path="/api/users/{user_id}", path_params=["user_id"])
    def update_a_user_by_id(self, user_id, **kwargs):
        pass

    @Methods.delete(path="/api/users/{user_id}", path_params=["user_id"])
    def delete_a_user_by_id(self, user_id, **kwargs):
        pass

    @Methods.post(path="/api/users/login")
    def login_a_user(self, **kwargs):
        pass
