from ..pet import Pet


class PetHelper(Pet):
    def __init__(self, client):
        super().__init__(client)

    def perform_create_and_get_id(self, data):
        self.client.req_kwargs.json = data
        res = self.client.pet.add_pet(**self.client.req_kwargs.kwargs)
        self.client.req_kwargs.reset()
        if res.response.status_code in (200, 201):
            return res.response.json().get("id")
        return None

    def perform_delete_by_id(self, resource_id):
        return self.delete_pet(resource_id)
