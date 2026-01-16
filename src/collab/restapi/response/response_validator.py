import json

from jsonpath_ng import parse


class ResponseValidator:
    def __init__(self, response):
        self.response = response
        self.json = JSONValidator(self)
        self.csv = CSVValidator(self)

    def is_scheme_http(self, response=None):
        if response is None:
            response = self.response
        return response.url.startswith("http:")

    def is_scheme_https(self, response=None):
        if response is None:
            response = self.response
        return response.url.startswith("https:")

    def validate_protocol_version(self, expected_protocol_version, response=None):
        if response is None:
            response = self.response
        actual_protocol_version = response.raw.version
        assert (
            actual_protocol_version == expected_protocol_version
        ), f"Actual protocol version is not matching expected protocol version. Actual: {actual_protocol_version} , Expected: {expected_protocol_version}."

    def validate_reason_phrase(self, expected_reason_phrase, response=None):
        if response is None:
            response = self.response
        actual_reason_phrase = response.reason
        assert (
            actual_reason_phrase == expected_reason_phrase
        ), f"Actual Reason is not matching with expected reason phrase. Actual: {actual_reason_phrase}, Expected: {expected_reason_phrase}."

    def is_status_code(self, expected_status_code, response=None):
        if response is None:
            response = self.response
        assert (
            int(response.status_code) == expected_status_code
        ), f"Actual Status code is not matching with expected status code. Actual: {response.status_code}, Expected: {expected_status_code}."


class JSONValidator:
    """
    JSON Validator/Utility class to validate the json response body with expected json nodes/values
    """

    def __init__(self, ctrl_obj):
        self.ctrl_obj = ctrl_obj

    def validate_node_in_response_body(self, node, expected_value=None, json_data=None):
        if json_data is None:
            json_data = self.ctrl_obj.response
        if node in json_data:
            assert True
            if expected_value is not None:
                actual_value = json_data[node]
                assert (
                    actual_value == expected_value
                ), f"Expected value for {node} is {expected_value} is not matching with actual value{actual_value}"
        else:
            assert False, f"{node} not exists"

    def validate_node_with_jsonpath_response(
        self, json_path, expected_value, json_data=None
    ):
        if json_data is None:
            json_data = self.ctrl_obj.response
        json_path_expr = parse(json_path)
        match = json_path_expr.find(json_data)
        assert (
            match[0].value == expected_value
        ), f"Expected value {expected_value} does not match with actual value {match[0].value} "

    def validate_node_list_with_jsonpath_response(
        self, json_path, expected_list, json_data=None
    ):
        if json_data is None:
            json_data = self.ctrl_obj.response
        json_path_expr = parse(json_path)
        match_list = json_path_expr.find(json_data)
        for match, item in zip(match_list, expected_list):
            assert (
                match.value == item
            ), f"Expected {item} does not match with actual value:{match.value}"

    def validate_if_node_does_not_exist(self, node, json_data=None):
        if json_data is None:
            json_data = self.ctrl_obj.response
        if node not in json_data:
            assert True
        else:
            assert False, f"{node} exists in given node"

    @staticmethod
    def get_child_nodes_from_parent_node(parent_node):
        nodes = []

        def flatten(x, name=""):
            if type(x) is dict:
                for a in x:
                    flatten(x[a], a)
                    nodes.append(a)
            elif type(x) is list:
                for a in x:
                    flatten(a, name)

        flatten(parent_node)
        return nodes

    @staticmethod
    def get_child_nodes_for_objects(objects):
        items = []
        nodes = json.loads(objects)
        for node in nodes:
            items.append(node)
        return items

    @staticmethod
    def validate_json(actual_json, expected_json):
        actual = json.loads(actual_json)
        expected = json.loads(expected_json)
        assert sorted(actual.items()) == sorted(
            expected.items()
        ), "Given Jsons are not matching"


class CSVValidator:
    """
    CSV Validator/Utility class to validate the csv response body with expected json nodes/values
    """

    def __init__(self, ctrl_obj):
        self.ctrl_obj = ctrl_obj

    @staticmethod
    def validate_header_list_in_response(csv_data, expected_list):
        for match, item in zip(csv_data[0], expected_list):
            assert (
                match == item
            ), f"Expected {item} does not match with actual value:{match}"

    def validate_column_list_in_response(self, csv_data, column_header, expected_list):
        pass

    def validate_column_entry_in_response(self, csv_data, expected_column_value):
        pass

    def validate_row_entry_in_response(self, csv_data, expected_column_value):
        pass


class XMLValidator:
    """
    XML Validator/Utility class to validate the xml response body with expected json nodes/values
    """

    def __init__(self) -> None:
        raise NotImplementedError
