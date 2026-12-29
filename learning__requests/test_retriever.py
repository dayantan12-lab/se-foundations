import pytest
from unittest.mock import patch
import retriever
import requests
import models

def test_send_requests_404():
    with patch("retriever.requests.request") as fake_request:
        fake_request.return_value.status_code = 404
        fake_request.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError("404 Not Found")
        with pytest.raises(models.UrlNotFoundError):
            retriever.send_request("GET", "https://api.github.com/users/does-not-exist")

def test_get_raises_403():
        with patch("retriever.requests.request") as fake_request:
            fake_request.return_value.status_code = 403
            fake_request.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError("403 Forbidden")
            with pytest.raises(models.MaxRequestError):
                retriever.send_request("GET", "https://api.github.com/users/does-not-exist")

def test_timeout_error():
     with patch("retriever.requests.request") as fake_request:
          fake_request.side_effect = requests.exceptions.Timeout("Timeout error")
          with pytest.raises(requests.exceptions.Timeout):
               retriever.send_request("GET", "https://api.github.com/users/dayantan12-lab")

def test_get_user_data():
    with patch("retriever.send_request") as fake_request:
        fake_request.return_value = {"email": None, "public_repos" : 67, "created_at": "2020-12-29T14:48:13Z" }
        assert retriever.get_user_data("random-test") == ("Email is not public", 67 ,"2020-12-29T14:48:13Z")

def test_send_request_receives_assigned_timeout():
     with patch("retriever.requests.request") as fake_request:
          retriever.send_request("get", "https://api.github.com/users/random-test", timeout= 5)
          sent = fake_request.call_args.kwargs
          assert sent["timeout"] == 5

def test_send_request_receives_default_timeout():
     with patch("retriever.requests.request") as fake_request:
          retriever.send_request("get", "https://api.github.com/users/random-test")
          sent = fake_request.call_args.kwargs
          assert sent["timeout"] == 3
    