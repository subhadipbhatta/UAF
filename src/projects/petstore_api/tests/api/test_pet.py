import pytest
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("TEST")


@pytest.fixture()
def cleanup_pets(client):
    """Collects pet IDs created during a test and deletes them in teardown."""
    pet_ids = []
    yield pet_ids
    for pid in pet_ids:
        client.pet.delete_pet(pid)


class TestPet:

    def test_create_pet(self, client, cleanup_pets):
        """Create a pet with name 'doggie' and status 'available'."""
        logger.info("Step: Create a new pet with name 'doggie' and status 'available'")
        client.req_kwargs.json = {
            "name": "doggie",
            "status": "available",
            "photoUrls": ["https://example.com/doggie.jpg"]
        }
        res = client.pet.add_pet(**client.req_kwargs.kwargs)
        res.is_status_code(200)
        pet_id = res.response.json().get("id")
        assert pet_id is not None, "Pet ID should be returned after creation"
        cleanup_pets.append(pet_id)
        client.req_kwargs.reset()

        logger.info(f"Step: Verify created pet has name 'doggie' — pet_id={pet_id}")
        assert res.response.json()["name"] == "doggie"
        assert res.response.json()["status"] == "available"

    def test_get_pet_by_id(self, client, cleanup_pets):
        """Create a pet, then get it by ID and verify the name matches."""
        logger.info("Step: Create a pet for retrieval test")
        client.req_kwargs.json = {
            "name": "doggie",
            "status": "available",
            "photoUrls": ["https://example.com/doggie.jpg"]
        }
        create_res = client.pet.add_pet(**client.req_kwargs.kwargs)
        create_res.is_status_code(200)
        pet_id = create_res.response.json()["id"]
        cleanup_pets.append(pet_id)
        client.req_kwargs.reset()

        logger.info(f"Step: Get pet by ID={pet_id} and verify name matches")
        res = client.pet.get_pet_by_id(pet_id)
        res.is_status_code(200)
        assert res.response.json()["name"] == "doggie", "Pet name should match 'doggie'"
        assert res.response.json()["id"] == pet_id, "Pet ID should match"

    def test_update_pet_status(self, client, cleanup_pets):
        """Create a pet, then update its status to 'sold'."""
        logger.info("Step: Create a pet to update")
        client.req_kwargs.json = {
            "name": "doggie",
            "status": "available",
            "photoUrls": ["https://example.com/doggie.jpg"]
        }
        create_res = client.pet.add_pet(**client.req_kwargs.kwargs)
        create_res.is_status_code(200)
        pet_id = create_res.response.json()["id"]
        cleanup_pets.append(pet_id)
        client.req_kwargs.reset()

        logger.info(f"Step: Update pet ID={pet_id} status to 'sold'")
        client.req_kwargs.json = {
            "id": pet_id,
            "name": "doggie",
            "status": "sold",
            "photoUrls": ["https://example.com/doggie.jpg"]
        }
        update_res = client.pet.update_pet(**client.req_kwargs.kwargs)
        update_res.is_status_code(200)
        client.req_kwargs.reset()

        logger.info("Step: Verify pet status is now 'sold'")
        get_res = client.pet.get_pet_by_id(pet_id)
        get_res.is_status_code(200)
        assert get_res.response.json()["status"] == "sold", "Pet status should be 'sold'"

    def test_delete_pet(self, client):
        """Create a pet, then delete it and verify it's gone."""
        logger.info("Step: Create a pet to delete")
        client.req_kwargs.json = {
            "name": "doggie",
            "status": "available",
            "photoUrls": ["https://example.com/doggie.jpg"]
        }
        create_res = client.pet.add_pet(**client.req_kwargs.kwargs)
        create_res.is_status_code(200)
        pet_id = create_res.response.json()["id"]
        client.req_kwargs.reset()

        logger.info(f"Step: Delete pet ID={pet_id}")
        delete_res = client.pet.delete_pet(pet_id)
        delete_res.is_status_code(200)

        logger.info("Step: Verify pet is deleted (expect 404)")
        get_res = client.pet.get_pet_by_id(pet_id)
        get_res.is_status_code(404)

    def test_find_pets_by_status(self, client):
        """Find pets by status 'available' and verify a list is returned."""
        logger.info("Step: Find pets by status 'available'")
        client.req_kwargs.params = {"status": "available"}
        res = client.pet.find_pets_by_status(**client.req_kwargs.kwargs)
        res.is_status_code(200)
        client.req_kwargs.reset()

        pets = res.response.json()
        assert isinstance(pets, list), "Response should be a list"
        assert len(pets) > 0, "At least one pet with status 'available' should exist"
        logger.info(f"Step: Verified {len(pets)} pet(s) returned with status 'available'")
