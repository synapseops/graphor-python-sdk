# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from graphor import Graphor, AsyncGraphor
from tests.utils import assert_matches_type
from graphor.types import (
    SourceAskResponse,
    SourceListResponse,
    SourceMoveResponse,
    SourceDeleteResponse,
    SourceExtractResponse,
    SourceIngestURLResponse,
    SourceReprocessResponse,
    SourceIndexBuildResponse,
    SourceIngestFileResponse,
    SourceGetElementsResponse,
    SourceListFoldersResponse,
    SourceCreateFolderResponse,
    SourceDeleteFolderResponse,
    SourceIngestGitHubResponse,
    SourceRemoveFolderResponse,
    SourceRenameFolderResponse,
    SourceIngestYoutubeResponse,
    SourceGetBuildStatusResponse,
    SourceRetrieveChunksResponse,
    SourceGetPageScreenshotResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSources:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Graphor) -> None:
        source = client.sources.list()
        assert_matches_type(SourceListResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Graphor) -> None:
        source = client.sources.list(
            file_ids=["string"],
            folder="Contracts/2026",
            recursive=True,
        )
        assert_matches_type(SourceListResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceListResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceListResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Graphor) -> None:
        source = client.sources.delete()
        assert_matches_type(SourceDeleteResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: Graphor) -> None:
        source = client.sources.delete(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            file_name="annual-report-2025.pdf",
            wait=True,
        )
        assert_matches_type(SourceDeleteResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.delete()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceDeleteResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.delete() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceDeleteResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ask(self, client: Graphor) -> None:
        source = client.sources.ask(
            question="What was the company's revenue in 2025?",
        )
        assert_matches_type(SourceAskResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ask_with_all_params(self, client: Graphor) -> None:
        source = client.sources.ask(
            question="What was the company's revenue in 2025?",
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            conversation_id="conv-9f8e7d6c-5b4a-3210-fedc-ba0987654321",
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            file_names=["string"],
            include_citation_images=True,
            include_citation_markup=True,
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            reset=True,
            thinking_level="accurate",
        )
        assert_matches_type(SourceAskResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_ask(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.ask(
            question="What was the company's revenue in 2025?",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceAskResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_ask(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.ask(
            question="What was the company's revenue in 2025?",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceAskResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_extract(self, client: Graphor) -> None:
        source = client.sources.extract(
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            user_instruction="Extract all invoice line items including product name, quantity, unit price, and total.",
        )
        assert_matches_type(SourceExtractResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_extract_with_all_params(self, client: Graphor) -> None:
        source = client.sources.extract(
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            user_instruction="Extract all invoice line items including product name, quantity, unit price, and total.",
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            file_names=["contract-draft.docx"],
            thinking_level="accurate",
        )
        assert_matches_type(SourceExtractResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_extract(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.extract(
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            user_instruction="Extract all invoice line items including product name, quantity, unit price, and total.",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceExtractResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_extract(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.extract(
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            user_instruction="Extract all invoice line items including product name, quantity, unit price, and total.",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceExtractResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_build_status(self, client: Graphor) -> None:
        source = client.sources.get_build_status(
            build_id="build_id",
        )
        assert_matches_type(SourceGetBuildStatusResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_build_status_with_all_params(self, client: Graphor) -> None:
        source = client.sources.get_build_status(
            build_id="build_id",
            page=0,
            page_size=0,
            suppress_elements=True,
            suppress_img_base64=True,
        )
        assert_matches_type(SourceGetBuildStatusResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_build_status(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.get_build_status(
            build_id="build_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceGetBuildStatusResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_build_status(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.get_build_status(
            build_id="build_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceGetBuildStatusResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get_build_status(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `build_id` but received ''"):
            client.sources.with_raw_response.get_build_status(
                build_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_elements(self, client: Graphor) -> None:
        source = client.sources.get_elements(
            file_id="file_id",
        )
        assert_matches_type(SourceGetElementsResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_elements_with_all_params(self, client: Graphor) -> None:
        source = client.sources.get_elements(
            file_id="file_id",
            element_ids=["string"],
            elements_to_remove=["string"],
            page=0,
            page_numbers=[0],
            page_size=1,
            suppress_img_base64=True,
            type="type",
        )
        assert_matches_type(SourceGetElementsResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_elements(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.get_elements(
            file_id="file_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceGetElementsResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_elements(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.get_elements(
            file_id="file_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceGetElementsResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_page_screenshot(self, client: Graphor) -> None:
        source = client.sources.get_page_screenshot(
            page_number=0,
            file_id="file_id",
        )
        assert_matches_type(SourceGetPageScreenshotResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_page_screenshot_with_all_params(self, client: Graphor) -> None:
        source = client.sources.get_page_screenshot(
            page_number=0,
            file_id="file_id",
            max_width=300,
        )
        assert_matches_type(SourceGetPageScreenshotResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_page_screenshot(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.get_page_screenshot(
            page_number=0,
            file_id="file_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceGetPageScreenshotResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_page_screenshot(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.get_page_screenshot(
            page_number=0,
            file_id="file_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceGetPageScreenshotResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get_page_screenshot(self, client: Graphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `file_id` but received ''"):
            client.sources.with_raw_response.get_page_screenshot(
                page_number=0,
                file_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_index_build(self, client: Graphor) -> None:
        source = client.sources.index_build(
            file_id="file_id",
        )
        assert_matches_type(SourceIndexBuildResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_index_build_with_all_params(self, client: Graphor) -> None:
        source = client.sources.index_build(
            file_id="file_id",
            build_id="build_id",
        )
        assert_matches_type(SourceIndexBuildResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_index_build(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.index_build(
            file_id="file_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceIndexBuildResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_index_build(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.index_build(
            file_id="file_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceIndexBuildResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ingest_file(self, client: Graphor) -> None:
        source = client.sources.ingest_file(
            file=b"Example data",
        )
        assert_matches_type(SourceIngestFileResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ingest_file_with_all_params(self, client: Graphor) -> None:
        source = client.sources.ingest_file(
            file=b"Example data",
            enrichment="enrichment",
            folder="Contracts/2026",
            indexing="indexing",
            method="fast",
        )
        assert_matches_type(SourceIngestFileResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_ingest_file(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.ingest_file(
            file=b"Example data",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceIngestFileResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_ingest_file(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.ingest_file(
            file=b"Example data",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceIngestFileResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ingest_github(self, client: Graphor) -> None:
        source = client.sources.ingest_github(
            url="https://github.com/langchain-ai/langchain",
        )
        assert_matches_type(SourceIngestGitHubResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ingest_github_with_all_params(self, client: Graphor) -> None:
        source = client.sources.ingest_github(
            url="https://github.com/langchain-ai/langchain",
            enrichment="enrichment",
            folder="Contracts/2026",
            indexing="indexing",
        )
        assert_matches_type(SourceIngestGitHubResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_ingest_github(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.ingest_github(
            url="https://github.com/langchain-ai/langchain",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceIngestGitHubResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_ingest_github(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.ingest_github(
            url="https://github.com/langchain-ai/langchain",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceIngestGitHubResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ingest_url(self, client: Graphor) -> None:
        source = client.sources.ingest_url(
            url="https://example.com/blog/ai-trends-2025",
        )
        assert_matches_type(SourceIngestURLResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ingest_url_with_all_params(self, client: Graphor) -> None:
        source = client.sources.ingest_url(
            url="https://example.com/blog/ai-trends-2025",
            crawl_urls=False,
            enrichment="enrichment",
            folder="Contracts/2026",
            indexing="indexing",
            method="balanced",
        )
        assert_matches_type(SourceIngestURLResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_ingest_url(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.ingest_url(
            url="https://example.com/blog/ai-trends-2025",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceIngestURLResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_ingest_url(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.ingest_url(
            url="https://example.com/blog/ai-trends-2025",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceIngestURLResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ingest_youtube(self, client: Graphor) -> None:
        source = client.sources.ingest_youtube(
            url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        )
        assert_matches_type(SourceIngestYoutubeResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_ingest_youtube_with_all_params(self, client: Graphor) -> None:
        source = client.sources.ingest_youtube(
            url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            enrichment="enrichment",
            folder="Contracts/2026",
            indexing="indexing",
        )
        assert_matches_type(SourceIngestYoutubeResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_ingest_youtube(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.ingest_youtube(
            url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceIngestYoutubeResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_ingest_youtube(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.ingest_youtube(
            url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceIngestYoutubeResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_reprocess(self, client: Graphor) -> None:
        source = client.sources.reprocess(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        )
        assert_matches_type(SourceReprocessResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_reprocess_with_all_params(self, client: Graphor) -> None:
        source = client.sources.reprocess(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            enrichment="enrichment",
            indexing="indexing",
            method="balanced",
        )
        assert_matches_type(SourceReprocessResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_reprocess(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.reprocess(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceReprocessResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_reprocess(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.reprocess(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceReprocessResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_chunks(self, client: Graphor) -> None:
        source = client.sources.retrieve_chunks(
            query="What was the company's net income in 2025?",
        )
        assert_matches_type(SourceRetrieveChunksResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_chunks_with_all_params(self, client: Graphor) -> None:
        source = client.sources.retrieve_chunks(
            query="What was the company's net income in 2025?",
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890", "b2c3d4e5-f6a7-8901-bcde-f12345678901"],
            file_names=["string"],
        )
        assert_matches_type(SourceRetrieveChunksResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_chunks(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.retrieve_chunks(
            query="What was the company's net income in 2025?",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceRetrieveChunksResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_chunks(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.retrieve_chunks(
            query="What was the company's net income in 2025?",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceRetrieveChunksResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_folders(self, client: Graphor) -> None:
        source = client.sources.list_folders()
        assert_matches_type(SourceListFoldersResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_folders(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.list_folders()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceListFoldersResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_folders(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.list_folders() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceListFoldersResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_folder(self, client: Graphor) -> None:
        source = client.sources.create_folder(
            folder="Contracts/2026",
        )
        assert_matches_type(SourceCreateFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_folder(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.create_folder(
            folder="Contracts/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceCreateFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_folder(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.create_folder(
            folder="Contracts/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceCreateFolderResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_rename_folder(self, client: Graphor) -> None:
        source = client.sources.rename_folder(
            folder="Contracts/2026",
            new_folder="Archive/2026",
        )
        assert_matches_type(SourceRenameFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_rename_folder_with_all_params(self, client: Graphor) -> None:
        source = client.sources.rename_folder(
            folder="Contracts/2026",
            new_folder="Archive/2026",
            merge=True,
        )
        assert_matches_type(SourceRenameFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_rename_folder(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.rename_folder(
            folder="Contracts/2026",
            new_folder="Archive/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceRenameFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_rename_folder(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.rename_folder(
            folder="Contracts/2026",
            new_folder="Archive/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceRenameFolderResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_remove_folder(self, client: Graphor) -> None:
        source = client.sources.remove_folder(
            folder="Contracts/2026",
        )
        assert_matches_type(SourceRemoveFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_remove_folder_with_all_params(self, client: Graphor) -> None:
        source = client.sources.remove_folder(
            folder="Contracts/2026",
            merge=True,
        )
        assert_matches_type(SourceRemoveFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_remove_folder(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.remove_folder(
            folder="Contracts/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceRemoveFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_remove_folder(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.remove_folder(
            folder="Contracts/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceRemoveFolderResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_folder(self, client: Graphor) -> None:
        source = client.sources.delete_folder(
            folder="Contracts/2026",
        )
        assert_matches_type(SourceDeleteFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete_folder(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.delete_folder(
            folder="Contracts/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceDeleteFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete_folder(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.delete_folder(
            folder="Contracts/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceDeleteFolderResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_move(self, client: Graphor) -> None:
        source = client.sources.move(
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            folder="Contracts/2026",
        )
        assert_matches_type(SourceMoveResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_move(self, client: Graphor) -> None:
        response = client.sources.with_raw_response.move(
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            folder="Contracts/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = response.parse()
        assert_matches_type(SourceMoveResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_move(self, client: Graphor) -> None:
        with client.sources.with_streaming_response.move(
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            folder="Contracts/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = response.parse()
            assert_matches_type(SourceMoveResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSources:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.list()
        assert_matches_type(SourceListResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.list(
            file_ids=["string"],
            folder="Contracts/2026",
            recursive=True,
        )
        assert_matches_type(SourceListResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceListResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceListResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.delete()
        assert_matches_type(SourceDeleteResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.delete(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            file_name="annual-report-2025.pdf",
            wait=True,
        )
        assert_matches_type(SourceDeleteResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.delete()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceDeleteResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.delete() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceDeleteResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ask(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ask(
            question="What was the company's revenue in 2025?",
        )
        assert_matches_type(SourceAskResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ask_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ask(
            question="What was the company's revenue in 2025?",
            brain_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            conversation_id="conv-9f8e7d6c-5b4a-3210-fedc-ba0987654321",
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            file_names=["string"],
            include_citation_images=True,
            include_citation_markup=True,
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            reset=True,
            thinking_level="accurate",
        )
        assert_matches_type(SourceAskResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_ask(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.ask(
            question="What was the company's revenue in 2025?",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceAskResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_ask(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.ask(
            question="What was the company's revenue in 2025?",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceAskResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_extract(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.extract(
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            user_instruction="Extract all invoice line items including product name, quantity, unit price, and total.",
        )
        assert_matches_type(SourceExtractResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_extract_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.extract(
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            user_instruction="Extract all invoice line items including product name, quantity, unit price, and total.",
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            file_names=["contract-draft.docx"],
            thinking_level="accurate",
        )
        assert_matches_type(SourceExtractResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_extract(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.extract(
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            user_instruction="Extract all invoice line items including product name, quantity, unit price, and total.",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceExtractResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_extract(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.extract(
            output_schema={
                "properties": "bar",
                "type": "bar",
            },
            user_instruction="Extract all invoice line items including product name, quantity, unit price, and total.",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceExtractResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_build_status(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.get_build_status(
            build_id="build_id",
        )
        assert_matches_type(SourceGetBuildStatusResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_build_status_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.get_build_status(
            build_id="build_id",
            page=0,
            page_size=0,
            suppress_elements=True,
            suppress_img_base64=True,
        )
        assert_matches_type(SourceGetBuildStatusResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_build_status(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.get_build_status(
            build_id="build_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceGetBuildStatusResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_build_status(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.get_build_status(
            build_id="build_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceGetBuildStatusResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get_build_status(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `build_id` but received ''"):
            await async_client.sources.with_raw_response.get_build_status(
                build_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_elements(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.get_elements(
            file_id="file_id",
        )
        assert_matches_type(SourceGetElementsResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_elements_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.get_elements(
            file_id="file_id",
            element_ids=["string"],
            elements_to_remove=["string"],
            page=0,
            page_numbers=[0],
            page_size=1,
            suppress_img_base64=True,
            type="type",
        )
        assert_matches_type(SourceGetElementsResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_elements(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.get_elements(
            file_id="file_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceGetElementsResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_elements(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.get_elements(
            file_id="file_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceGetElementsResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_page_screenshot(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.get_page_screenshot(
            page_number=0,
            file_id="file_id",
        )
        assert_matches_type(SourceGetPageScreenshotResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_page_screenshot_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.get_page_screenshot(
            page_number=0,
            file_id="file_id",
            max_width=300,
        )
        assert_matches_type(SourceGetPageScreenshotResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_page_screenshot(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.get_page_screenshot(
            page_number=0,
            file_id="file_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceGetPageScreenshotResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_page_screenshot(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.get_page_screenshot(
            page_number=0,
            file_id="file_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceGetPageScreenshotResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get_page_screenshot(self, async_client: AsyncGraphor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `file_id` but received ''"):
            await async_client.sources.with_raw_response.get_page_screenshot(
                page_number=0,
                file_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_index_build(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.index_build(
            file_id="file_id",
        )
        assert_matches_type(SourceIndexBuildResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_index_build_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.index_build(
            file_id="file_id",
            build_id="build_id",
        )
        assert_matches_type(SourceIndexBuildResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_index_build(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.index_build(
            file_id="file_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceIndexBuildResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_index_build(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.index_build(
            file_id="file_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceIndexBuildResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ingest_file(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ingest_file(
            file=b"Example data",
        )
        assert_matches_type(SourceIngestFileResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ingest_file_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ingest_file(
            file=b"Example data",
            enrichment="enrichment",
            folder="Contracts/2026",
            indexing="indexing",
            method="fast",
        )
        assert_matches_type(SourceIngestFileResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_ingest_file(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.ingest_file(
            file=b"Example data",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceIngestFileResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_ingest_file(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.ingest_file(
            file=b"Example data",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceIngestFileResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ingest_github(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ingest_github(
            url="https://github.com/langchain-ai/langchain",
        )
        assert_matches_type(SourceIngestGitHubResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ingest_github_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ingest_github(
            url="https://github.com/langchain-ai/langchain",
            enrichment="enrichment",
            folder="Contracts/2026",
            indexing="indexing",
        )
        assert_matches_type(SourceIngestGitHubResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_ingest_github(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.ingest_github(
            url="https://github.com/langchain-ai/langchain",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceIngestGitHubResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_ingest_github(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.ingest_github(
            url="https://github.com/langchain-ai/langchain",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceIngestGitHubResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ingest_url(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ingest_url(
            url="https://example.com/blog/ai-trends-2025",
        )
        assert_matches_type(SourceIngestURLResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ingest_url_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ingest_url(
            url="https://example.com/blog/ai-trends-2025",
            crawl_urls=False,
            enrichment="enrichment",
            folder="Contracts/2026",
            indexing="indexing",
            method="balanced",
        )
        assert_matches_type(SourceIngestURLResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_ingest_url(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.ingest_url(
            url="https://example.com/blog/ai-trends-2025",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceIngestURLResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_ingest_url(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.ingest_url(
            url="https://example.com/blog/ai-trends-2025",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceIngestURLResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ingest_youtube(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ingest_youtube(
            url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        )
        assert_matches_type(SourceIngestYoutubeResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_ingest_youtube_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.ingest_youtube(
            url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            enrichment="enrichment",
            folder="Contracts/2026",
            indexing="indexing",
        )
        assert_matches_type(SourceIngestYoutubeResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_ingest_youtube(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.ingest_youtube(
            url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceIngestYoutubeResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_ingest_youtube(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.ingest_youtube(
            url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceIngestYoutubeResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_reprocess(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.reprocess(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        )
        assert_matches_type(SourceReprocessResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_reprocess_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.reprocess(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
            enrichment="enrichment",
            indexing="indexing",
            method="balanced",
        )
        assert_matches_type(SourceReprocessResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_reprocess(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.reprocess(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceReprocessResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_reprocess(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.reprocess(
            file_id="a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceReprocessResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_chunks(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.retrieve_chunks(
            query="What was the company's net income in 2025?",
        )
        assert_matches_type(SourceRetrieveChunksResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_chunks_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.retrieve_chunks(
            query="What was the company's net income in 2025?",
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890", "b2c3d4e5-f6a7-8901-bcde-f12345678901"],
            file_names=["string"],
        )
        assert_matches_type(SourceRetrieveChunksResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_chunks(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.retrieve_chunks(
            query="What was the company's net income in 2025?",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceRetrieveChunksResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_chunks(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.retrieve_chunks(
            query="What was the company's net income in 2025?",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceRetrieveChunksResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_folders(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.list_folders()
        assert_matches_type(SourceListFoldersResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_folders(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.list_folders()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceListFoldersResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_folders(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.list_folders() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceListFoldersResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_folder(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.create_folder(
            folder="Contracts/2026",
        )
        assert_matches_type(SourceCreateFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_folder(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.create_folder(
            folder="Contracts/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceCreateFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_folder(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.create_folder(
            folder="Contracts/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceCreateFolderResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_rename_folder(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.rename_folder(
            folder="Contracts/2026",
            new_folder="Archive/2026",
        )
        assert_matches_type(SourceRenameFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_rename_folder_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.rename_folder(
            folder="Contracts/2026",
            new_folder="Archive/2026",
            merge=True,
        )
        assert_matches_type(SourceRenameFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_rename_folder(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.rename_folder(
            folder="Contracts/2026",
            new_folder="Archive/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceRenameFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_rename_folder(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.rename_folder(
            folder="Contracts/2026",
            new_folder="Archive/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceRenameFolderResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_remove_folder(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.remove_folder(
            folder="Contracts/2026",
        )
        assert_matches_type(SourceRemoveFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_remove_folder_with_all_params(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.remove_folder(
            folder="Contracts/2026",
            merge=True,
        )
        assert_matches_type(SourceRemoveFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_remove_folder(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.remove_folder(
            folder="Contracts/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceRemoveFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_remove_folder(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.remove_folder(
            folder="Contracts/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceRemoveFolderResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_folder(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.delete_folder(
            folder="Contracts/2026",
        )
        assert_matches_type(SourceDeleteFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete_folder(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.delete_folder(
            folder="Contracts/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceDeleteFolderResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete_folder(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.delete_folder(
            folder="Contracts/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceDeleteFolderResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_move(self, async_client: AsyncGraphor) -> None:
        source = await async_client.sources.move(
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            folder="Contracts/2026",
        )
        assert_matches_type(SourceMoveResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_move(self, async_client: AsyncGraphor) -> None:
        response = await async_client.sources.with_raw_response.move(
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            folder="Contracts/2026",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        source = await response.parse()
        assert_matches_type(SourceMoveResponse, source, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_move(self, async_client: AsyncGraphor) -> None:
        async with async_client.sources.with_streaming_response.move(
            file_ids=["a1b2c3d4-e5f6-7890-abcd-ef1234567890"],
            folder="Contracts/2026",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            source = await response.parse()
            assert_matches_type(SourceMoveResponse, source, path=["response"])

        assert cast(Any, response.is_closed) is True
