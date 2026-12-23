from __future__ import annotations

import os
from typing import Any, cast

import pytest

from graphor import Graphor, AsyncGraphor
from tests.utils import assert_matches_type
from graphor.types import (
    BrainDetail,
    BrainEditResponse,
    BrainListResponse,
    BrainReadResponse,
    BrainFilesResponse,
    BrainCreateResponse,
    BrainRestoreResponse,
    BrainVersionsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestBrains:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Graphor) -> None:
        brain = client.brains.list()
        assert_matches_type(BrainListResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainListResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainListResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Graphor) -> None:
        brain = client.brains.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainDetail, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Graphor) -> None:
        brain = client.brains.create(
            name="Contracts",
        )
        assert_matches_type(BrainCreateResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Graphor) -> None:
        brain = client.brains.create(
            name="Contracts",
            auto_update=True,
            description="description",
            guidance="guidance",
            source_folders=["Contracts"],
        )
        assert_matches_type(BrainCreateResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.create(
            name="Contracts",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainCreateResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.create(
            name="Contracts",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainCreateResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Graphor) -> None:
        brain = client.brains.update(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Graphor) -> None:
        brain = client.brains.update(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            auto_update=True,
            description="description",
            name="Contracts",
            source_folders=["Contracts"],
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.update(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.update(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainDetail, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.update(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Graphor) -> None:
        brain = client.brains.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert brain is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert brain is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert brain is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_build(self, client: Graphor) -> None:
        brain = client.brains.build(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            mode="update",
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_build(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.build(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            mode="update",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_build(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.build(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            mode="update",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainDetail, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_build(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.build(
                brain_id="",
                mode="update",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_build(self, client: Graphor) -> None:
        brain = client.brains.cancel_build(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_cancel_build(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.cancel_build(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_cancel_build(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.cancel_build(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainDetail, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_cancel_build(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.cancel_build(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_files(self, client: Graphor) -> None:
        brain = client.brains.files(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainFilesResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_files_with_all_params(self, client: Graphor) -> None:
        brain = client.brains.files(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            depth=1,
            limit=200,
            offset=0,
            path="topics",
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        )
        assert_matches_type(BrainFilesResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_files(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.files(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainFilesResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_files(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.files(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainFilesResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_files(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.files(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_read(self, client: Graphor) -> None:
        brain = client.brains.read(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            path="index.md",
        )
        assert_matches_type(BrainReadResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_read_with_all_params(self, client: Graphor) -> None:
        brain = client.brains.read(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            path="index.md",
            max_chars=1000,
            max_lines=1,
            start_char=0,
            start_line=1,
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        )
        assert_matches_type(BrainReadResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_read(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.read(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            path="index.md",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainReadResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_read(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.read(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            path="index.md",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainReadResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_read(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.read(
                brain_id="",
                path="index.md",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_versions(self, client: Graphor) -> None:
        brain = client.brains.versions(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainVersionsResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_versions(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.versions(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainVersionsResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_versions(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.versions(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainVersionsResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_versions(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.versions(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_edit(self, client: Graphor) -> None:
        brain = client.brains.edit(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            changes=[
                {
                    "content": "content",
                    "op": "put",
                    "path": "index.md",
                }
            ],
        )
        assert_matches_type(BrainEditResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_edit_with_all_params(self, client: Graphor) -> None:
        brain = client.brains.edit(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            changes=[
                {
                    "content": "content",
                    "op": "put",
                    "path": "index.md",
                    "expected_sha256": "expected_sha256",
                }
            ],
        )
        assert_matches_type(BrainEditResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_edit(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.edit(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            changes=[
                {
                    "content": "content",
                    "op": "put",
                    "path": "index.md",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainEditResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_edit(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.edit(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            changes=[
                {
                    "content": "content",
                    "op": "put",
                    "path": "index.md",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainEditResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_edit(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.edit(
                brain_id="",
                changes=[
                    {
                        "content": "content",
                        "op": "put",
                        "path": "index.md",
                    }
                ],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_restore(self, client: Graphor) -> None:
        brain = client.brains.restore(
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        )
        assert_matches_type(BrainRestoreResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_restore(self, client: Graphor) -> None:
        response = client.brains.with_raw_response.restore(
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = response.parse()
        assert_matches_type(BrainRestoreResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_restore(self, client: Graphor) -> None:
        with client.brains.with_streaming_response.restore(
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = response.parse()
            assert_matches_type(BrainRestoreResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_restore(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            client.brains.with_raw_response.restore(
                version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
                brain_id="",
                expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            client.brains.with_raw_response.restore(
                version_id="",
                brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            )


class TestAsyncBrains:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.list()
        assert_matches_type(BrainListResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainListResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainListResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainDetail, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.create(
            name="Contracts",
        )
        assert_matches_type(BrainCreateResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.create(
            name="Contracts",
            auto_update=True,
            description="description",
            guidance="guidance",
            source_folders=["Contracts"],
        )
        assert_matches_type(BrainCreateResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.create(
            name="Contracts",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainCreateResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.create(
            name="Contracts",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainCreateResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.update(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.update(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            auto_update=True,
            description="description",
            name="Contracts",
            source_folders=["Contracts"],
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.update(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.update(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainDetail, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.update(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert brain is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert brain is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert brain is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_build(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.build(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            mode="update",
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_build(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.build(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            mode="update",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_build(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.build(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            mode="update",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainDetail, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_build(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.build(
                brain_id="",
                mode="update",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_build(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.cancel_build(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_cancel_build(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.cancel_build(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainDetail, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_cancel_build(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.cancel_build(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainDetail, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_cancel_build(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.cancel_build(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_files(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.files(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainFilesResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_files_with_all_params(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.files(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            depth=1,
            limit=200,
            offset=0,
            path="topics",
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        )
        assert_matches_type(BrainFilesResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_files(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.files(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainFilesResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_files(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.files(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainFilesResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_files(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.files(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_read(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.read(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            path="index.md",
        )
        assert_matches_type(BrainReadResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_read_with_all_params(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.read(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            path="index.md",
            max_chars=1000,
            max_lines=1,
            start_char=0,
            start_line=1,
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        )
        assert_matches_type(BrainReadResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_read(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.read(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            path="index.md",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainReadResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_read(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.read(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            path="index.md",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainReadResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_read(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.read(
                brain_id="",
                path="index.md",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_versions(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.versions(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BrainVersionsResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_versions(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.versions(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainVersionsResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_versions(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.versions(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainVersionsResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_versions(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.versions(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_edit(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.edit(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            changes=[
                {
                    "content": "content",
                    "op": "put",
                    "path": "index.md",
                }
            ],
        )
        assert_matches_type(BrainEditResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_edit_with_all_params(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.edit(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            changes=[
                {
                    "content": "content",
                    "op": "put",
                    "path": "index.md",
                    "expected_sha256": "expected_sha256",
                }
            ],
        )
        assert_matches_type(BrainEditResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_edit(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.edit(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            changes=[
                {
                    "content": "content",
                    "op": "put",
                    "path": "index.md",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainEditResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_edit(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.edit(
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            changes=[
                {
                    "content": "content",
                    "op": "put",
                    "path": "index.md",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainEditResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_edit(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.edit(
                brain_id="",
                changes=[
                    {
                        "content": "content",
                        "op": "put",
                        "path": "index.md",
                    }
                ],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_restore(self, async_client: AsyncGraphor) -> None:
        brain = await async_client.brains.restore(
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        )
        assert_matches_type(BrainRestoreResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_restore(self, async_client: AsyncGraphor) -> None:
        response = await async_client.brains.with_raw_response.restore(
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        brain = await response.parse()
        assert_matches_type(BrainRestoreResponse, brain, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_restore(self, async_client: AsyncGraphor) -> None:
        async with async_client.brains.with_streaming_response.restore(
            version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            brain = await response.parse()
            assert_matches_type(BrainRestoreResponse, brain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_restore(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brain_id` but received ''"):
            await async_client.brains.with_raw_response.restore(
                version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
                brain_id="",
                expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            await async_client.brains.with_raw_response.restore(
                version_id="",
                brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                expected_version_id="5f1c8a52-3d0e-4b7a-9c55-0a1d2e3f4b5c",
            )
