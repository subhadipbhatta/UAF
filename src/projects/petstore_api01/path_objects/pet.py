from collab.restapi.base.base_path import BasePath
from collab.restapi.request.request_decorators import Methods


class Pet(BasePath):
    def __init__(self, client):
        super().__init__(client)

    @Methods.post(path="/pet")
    def add_pet(self, **kwargs):
        pass

    @Methods.put(path="/pet")
    def update_pet(self, **kwargs):
        pass

    @Methods.get(path="/pet/findByStatus")
    def find_pets_by_status(self, **kwargs):
        pass

    @Methods.get(path="/pet/findByTags")
    def find_pets_by_tags(self, **kwargs):
        pass

    @Methods.get(path="/pet/{petId}", path_params=["petId"])
    def get_pet_by_id(self, petId, **kwargs):
        pass

    @Methods.post(path="/pet/{petId}", path_params=["petId"])
    def update_pet_with_form(self, petId, **kwargs):
        pass

    @Methods.delete(path="/pet/{petId}", path_params=["petId"])
    def delete_pet(self, petId, **kwargs):
        pass

    @Methods.post(path="/pet/{petId}/uploadImage", path_params=["petId"])
    def upload_file(self, petId, **kwargs):
        pass
