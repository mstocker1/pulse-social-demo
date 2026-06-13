"""Pagination styles for the JSON API."""
from rest_framework.pagination import CursorPagination, PageNumberPagination


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 25
    page_size_query_param = "page_size"
    max_page_size = 100


class CursorTimelinePagination(CursorPagination):
    """Stable cursor pagination for fast-moving timelines."""

    page_size = 30
    ordering = "-created_at"
